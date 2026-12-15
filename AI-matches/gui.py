import random
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from typing import Dict, List, Optional
from main import MatchGame

GUI_TEXTS: Dict[str, Dict[str, str]] = {
    "ru": {
        "title": "AI-Matches (MENACE RL)",
        "board_frame": "Игровое поле",
        "memory_frame": "Память ИИ (Вероятности ходов)",
        "storage_frame": "Управление снимками модели",
        "welcome": "Добро пожаловать!",
        "matches_setup": "Спичек в игре:",
        "apply_btn": "Применить",
        "matches_left": "Осталось спичек: {n}",
        "take_btn": "Взять {i}",
        "self_learn": "Самообучение ИИ",
        "new_game": "Новая игра",
        "train_btn": "Обучить (500 игр)",
        "reset_btn": "Сброс памяти",
        "col_matches": "Спичек",
        "col_take": "Взять {v}",
        "col_total": "Бусин",
        "losing_pos": "0 (проигр.)",
        "first_ai": "Жребий: первый ход за ИИ...",
        "first_player": "Жребий: ваш ход! Возьмите 1, 2 или 3 спички.",
        "player_took": "Вы взяли {count}. Думает ИИ...",
        "ai_surrender": "ИИ: «Похоже, я проиграл...» Беру 1 спичку.",
        "ai_took": "ИИ взял спичек: {choice}. Ваш ход!",
        "win": "ПОБЕДА! Вы забрали последнюю спичку.",
        "lose": "ПОРАЖЕНИЕ! ИИ забрал последнюю спичку.",
        "train_done_title": "Обучение завершено",
        "train_done_msg": "ИИ сыграл {games} тренировочных партий!",
        "save_btn": "Сохранить",
        "load_btn": "Загрузить",
        "del_btn": "Удалить",
        "save_prompt": "Введите имя для сохранения модели:",
        "save_title": "Сохранение модели",
        "confirm_reset": "Вы уверены, что хотите сбросить память ИИ?",
        "confirm_resize": "Изменение числа спичек пересоздаст модель. Продолжить?",
        "confirm_del": "Удалить сохранение '{name}'?",
        "confirm_title": "Подтверждение",
        "err_no_select": "Выберите сохранение из списка.",
        "err_invalid_matches": "Укажите число спичек от 4 до 50.",
        "info_title": "Информация",
        "err_title": "Ошибка",
    },
    "en": {
        "title": "AI-Matches (MENACE RL)",
        "board_frame": "Game Board",
        "memory_frame": "AI Memory (Move Probabilities)",
        "storage_frame": "Model Snapshots Storage",
        "welcome": "Welcome!",
        "matches_setup": "Total matches:",
        "apply_btn": "Apply",
        "matches_left": "Matches left: {n}",
        "take_btn": "Take {i}",
        "self_learn": "AI Self-Learning",
        "new_game": "New Game",
        "train_btn": "Train (500 games)",
        "reset_btn": "Reset Memory",
        "col_matches": "Matches",
        "col_take": "Take {v}",
        "col_total": "Beads",
        "losing_pos": "0 (losing)",
        "first_ai": "Coin toss: AI goes first...",
        "first_player": "Coin toss: your turn! Take 1, 2, or 3 matches.",
        "player_took": "You took {count}. AI is thinking...",
        "ai_surrender": "AI: 'Looks like I lost...' Taking 1 match.",
        "ai_took": "AI took {choice} match(es). Your turn!",
        "win": "VICTORY! You took the last match.",
        "lose": "DEFEAT! AI took the last match.",
        "train_done_title": "Training Complete",
        "train_done_msg": "AI played {games} training games!",
        "save_btn": "Save",
        "load_btn": "Load",
        "del_btn": "Delete",
        "save_prompt": "Enter snapshot name to save:",
        "save_title": "Save Model",
        "confirm_reset": "Are you sure you want to reset AI memory?",
        "confirm_resize": "Changing matches count will recreate the model. Continue?",
        "confirm_del": "Delete snapshot '{name}'?",
        "confirm_title": "Confirmation",
        "err_no_select": "Please select a snapshot from the list.",
        "err_invalid_matches": "Enter a number of matches between 4 and 50.",
        "info_title": "Information",
        "err_title": "Error",
    },
}


class MatchesGUI:
    def __init__(self, root: tk.Tk, total_matches: int = 15, lang: str = "ru") -> None:
        self.root = root
        self.total_matches: int = total_matches

        # Используем MatchGame из main.py как ядро логики и хранилища
        self.game = MatchGame(matches_count=self.total_matches, lang=lang)
        self.matches_left: int = self.total_matches
        self.learning_var = tk.BooleanVar(value=self.game.learning)
        self.lang_var = tk.StringVar(value=self.game.lang)
        self.matches_var = tk.StringVar(value=str(self.total_matches))
        self.game_over: bool = False
        self.pending_ai_job: Optional[str] = None

        self.root.geometry("920x590")
        self.root.minsize(850, 530)
        self.root.resizable(True, True)

        self._build_ui()
        self._apply_language()
        self.refresh_snapshots_list()
        self.update_stats_table()
        self.start_new_game()

    def gt(self, key: str, **kwargs: object) -> str:
        """Возвращает строку интерфейса GUI на текущем языке."""
        return GUI_TEXTS[self.game.lang][key].format(**kwargs)

    def _build_ui(self) -> None:
        # Верхняя панель — выбор числа спичек слева и переключатель языка справа
        top_bar = ttk.Frame(self.root)
        top_bar.pack(side=tk.TOP, fill=tk.X, padx=10, pady=(6, 0))

        # Настройка числа спичек
        matches_setup_frame = ttk.Frame(top_bar)
        matches_setup_frame.pack(side=tk.LEFT)

        self.matches_setup_lbl = ttk.Label(matches_setup_frame)
        self.matches_setup_lbl.pack(side=tk.LEFT, padx=(0, 5))

        self.matches_spin = ttk.Spinbox(
            matches_setup_frame, from_=4, to=50, width=5, textvariable=self.matches_var
        )
        self.matches_spin.pack(side=tk.LEFT, padx=(0, 5))

        self.apply_matches_btn = ttk.Button(
            matches_setup_frame, width=11, command=self._on_apply_matches
        )
        self.apply_matches_btn.pack(side=tk.LEFT)

        # Переключатель языка
        lang_frame = ttk.Frame(top_bar)
        lang_frame.pack(side=tk.RIGHT)
        ttk.Label(lang_frame, text="Language / Язык:").pack(side=tk.LEFT, padx=(0, 5))
        ttk.Radiobutton(
            lang_frame, text="RU", variable=self.lang_var, value="ru", command=self._on_lang_change
        ).pack(side=tk.LEFT, padx=2)
        ttk.Radiobutton(
            lang_frame, text="EN", variable=self.lang_var, value="en", command=self._on_lang_change
        ).pack(side=tk.LEFT, padx=2)

        # Основной контейнер
        main_container = ttk.Frame(self.root)
        main_container.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=8)

        # Левая панель — Игровое поле и управление хранилищем
        left_column = ttk.Frame(main_container)
        left_column.pack(side=tk.LEFT, fill=tk.Y, expand=False, padx=(0, 12))

        self.left_frame = ttk.LabelFrame(left_column, padding=12)
        self.left_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.status_label = ttk.Label(
            self.left_frame, font=("Arial", 11, "bold"), wraplength=340, justify=tk.CENTER
        )
        self.status_label.pack(pady=(0, 10))

        self.canvas = tk.Canvas(
            self.left_frame, width=330, height=120, bg="#f4f4f4", relief=tk.SUNKEN, bd=1
        )
        self.canvas.pack(pady=5)

        self.count_label = ttk.Label(self.left_frame, font=("Arial", 10))
        self.count_label.pack(pady=5)

        # Кнопки хода игрока
        btn_frame = ttk.Frame(self.left_frame)
        btn_frame.pack(pady=10)

        self.take_buttons: List[ttk.Button] = []
        for i in self.game.model.default_values:
            btn = ttk.Button(btn_frame, width=10, command=lambda x=i: self.player_turn(x))
            btn.pack(side=tk.LEFT, padx=5)
            self.take_buttons.append(btn)

        # Управление обучением и перезапуск
        ctrl_frame = ttk.Frame(self.left_frame)
        ctrl_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(5, 0))

        self.learn_check = ttk.Checkbutton(
            ctrl_frame, variable=self.learning_var, command=self._on_learning_toggle
        )
        self.learn_check.pack(side=tk.TOP, anchor=tk.W, pady=(0, 5))

        self.new_game_btn = ttk.Button(ctrl_frame, command=self.start_new_game)
        self.new_game_btn.pack(side=tk.LEFT, padx=(0, 5))

        self.train_btn = ttk.Button(ctrl_frame, command=self.auto_train)
        self.train_btn.pack(side=tk.LEFT, padx=5)

        self.reset_btn = ttk.Button(ctrl_frame, command=self.reset_model)
        self.reset_btn.pack(side=tk.RIGHT)

        # Панель сохранения и загрузки модели
        self.storage_frame = ttk.LabelFrame(left_column, padding=10)
        self.storage_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(10, 0))

        self.snapshot_combo = ttk.Combobox(self.storage_frame, state="readonly", width=16)
        self.snapshot_combo.pack(side=tk.LEFT, padx=(0, 5))

        self.save_btn = ttk.Button(self.storage_frame, width=9, command=self.save_snapshot)
        self.save_btn.pack(side=tk.LEFT, padx=2)

        self.load_btn = ttk.Button(self.storage_frame, width=9, command=self.load_snapshot)
        self.load_btn.pack(side=tk.LEFT, padx=2)

        self.del_btn = ttk.Button(self.storage_frame, width=8, command=self.delete_snapshot)
        self.del_btn.pack(side=tk.LEFT, padx=(2, 0))

        # Правая панель — Таблица «спичечных коробков»
        self.right_frame = ttk.LabelFrame(main_container, padding=10)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        columns = ("matches", "p1", "p2", "p3", "total")
        self.tree = ttk.Treeview(self.right_frame, columns=columns, show="headings", height=16)

        scrollbar = ttk.Scrollbar(self.right_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.column("matches", width=65, minwidth=55, anchor=tk.CENTER, stretch=True)
        self.tree.column("p1", width=75, minwidth=65, anchor=tk.CENTER, stretch=True)
        self.tree.column("p2", width=75, minwidth=65, anchor=tk.CENTER, stretch=True)
        self.tree.column("p3", width=75, minwidth=65, anchor=tk.CENTER, stretch=True)
        self.tree.column("total", width=95, minwidth=85, anchor=tk.CENTER, stretch=True)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def _apply_language(self) -> None:
        """Обновляет все подписи интерфейса при смене языка."""
        self.root.title(self.gt("title"))
        self.matches_setup_lbl.config(text=self.gt("matches_setup"))
        self.apply_matches_btn.config(text=self.gt("apply_btn"))
        self.left_frame.config(text=self.gt("board_frame"))
        self.right_frame.config(text=self.gt("memory_frame"))
        self.storage_frame.config(text=self.gt("storage_frame"))
        self.count_label.config(text=self.gt("matches_left", n=self.matches_left))

        for idx, btn in enumerate(self.take_buttons):
            val = self.game.model.default_values[idx]
            btn.config(text=self.gt("take_btn", i=val))

        self.learn_check.config(text=self.gt("self_learn"))
        self.new_game_btn.config(text=self.gt("new_game"))
        self.train_btn.config(text=self.gt("train_btn"))
        self.reset_btn.config(text=self.gt("reset_btn"))

        self.save_btn.config(text=self.gt("save_btn"))
        self.load_btn.config(text=self.gt("load_btn"))
        self.del_btn.config(text=self.gt("del_btn"))

        self.tree.heading("matches", text=self.gt("col_matches"))
        self.tree.heading("p1", text=self.gt("col_take", v=1))
        self.tree.heading("p2", text=self.gt("col_take", v=2))
        self.tree.heading("p3", text=self.gt("col_take", v=3))
        self.tree.heading("total", text=self.gt("col_total"))

    def _on_apply_matches(self) -> None:
        """Применяет новое количество спичек и пересоздает модель."""
        raw_val = self.matches_var.get().strip()
        if not raw_val.isdigit():
            messagebox.showerror(self.gt("err_title"), self.gt("err_invalid_matches"))
            self.matches_var.set(str(self.total_matches))
            return

        new_count = int(raw_val)
        if new_count < 4 or new_count > 50:
            messagebox.showerror(self.gt("err_title"), self.gt("err_invalid_matches"))
            self.matches_var.set(str(self.total_matches))
            return

        if new_count == self.total_matches:
            return

        if not messagebox.askyesno(self.gt("confirm_title"), self.gt("confirm_resize")):
            self.matches_var.set(str(self.total_matches))
            return

        self._cancel_pending_ai()
        self.total_matches = new_count
        self.game.model.get_new_model(self.total_matches + 1)
        self.update_stats_table()
        self.start_new_game()

    def _on_lang_change(self) -> None:
        new_lang = self.lang_var.get()
        self.game._cmd_lang(["lang", new_lang])
        self._apply_language()
        self.update_stats_table()

    def _on_learning_toggle(self) -> None:
        self.game.learning = self.learning_var.get()

    def _cancel_pending_ai(self) -> None:
        if self.pending_ai_job is not None:
            self.root.after_cancel(self.pending_ai_job)
            self.pending_ai_job = None

    def draw_matches(self) -> None:
        """Отрисовка спичек на холсте с адаптивным масштабированием."""
        self.canvas.delete("all")
        self.count_label.config(text=self.gt("matches_left", n=self.matches_left))

        if self.matches_left > 0:
            canvas_width = 330
            margin = 16
            avail_width = canvas_width - 2 * margin
            # Адаптивный шаг: если спичек много (до 50), уменьшаем расстояние и толщину
            spacing = min(19.0, avail_width / max(1, self.matches_left))
            stick_w = max(2, min(4, int(spacing * 0.35)))
            head_pad = max(1, min(2, int(spacing * 0.2)))

            total_drawn_w = (self.matches_left - 1) * spacing + stick_w
            start_x = (canvas_width - total_drawn_w) / 2

            for i in range(self.matches_left):
                x = start_x + i * spacing
                self.canvas.create_rectangle(
                    x, 30, x + stick_w, 105, fill="#deb887", outline="#b8860b"
                )
                self.canvas.create_oval(
                    x - head_pad, 20, x + stick_w + head_pad, 32, fill="#b22222", outline="#800000"
                )

        for idx, btn in enumerate(self.take_buttons):
            val = self.game.model.default_values[idx]
            if self.game_over or val > self.matches_left:
                btn.config(state=tk.DISABLED)
            else:
                btn.config(state=tk.NORMAL)

    def start_new_game(self) -> None:
        self._cancel_pending_ai()
        self.total_matches = len(self.game.model.model)
        self.matches_var.set(str(self.total_matches))
        self.matches_left = self.total_matches
        self.game_over = False
        self.game.model.clear_steps()
        self.draw_matches()

        if random.choice([True, False]):
            self.status_label.config(text=self.gt("first_ai"))
            for btn in self.take_buttons:
                btn.config(state=tk.DISABLED)
            self.pending_ai_job = self.root.after(600, self.ai_turn)
        else:
            self.status_label.config(text=self.gt("first_player"))

    def player_turn(self, count: int) -> None:
        if self.game_over or count > self.matches_left:
            return

        self.matches_left -= count
        self.draw_matches()

        if self.matches_left == 0:
            self.finish_game(player_won=True)
            return

        self.status_label.config(text=self.gt("player_took", count=count))
        for btn in self.take_buttons:
            btn.config(state=tk.DISABLED)

        self.pending_ai_job = self.root.after(500, self.ai_turn)

    def ai_turn(self) -> None:
        self.pending_ai_job = None
        if self.game_over:
            return

        choice = self.game.model.choice(self.matches_left)
        if choice == 0:
            choice = 1
            msg = self.gt("ai_surrender")
        else:
            msg = self.gt("ai_took", choice=choice)

        self.matches_left -= choice
        self.draw_matches()

        if self.matches_left == 0:
            self.finish_game(player_won=False)
        else:
            self.status_label.config(text=msg)

    def finish_game(self, player_won: bool) -> None:
        self.game_over = True
        self.draw_matches()

        if player_won:
            self.status_label.config(text=self.gt("win"))
            if self.game.learning:
                try:
                    self.game.model.punishment()
                except IndexError:
                    self.game.model.clear_steps()
        else:
            self.status_label.config(text=self.gt("lose"))
            if self.game.learning:
                self.game.model.encouragement()

        self.game.model.clear_steps()
        self.update_stats_table()

    def update_stats_table(self) -> None:
        """Обновление таблицы вероятностей из модели MatchGame."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        choices = self.game.model.default_values
        losing_text = self.gt("losing_pos")

        for matches, beads in sorted(self.game.model.model.items()):
            total = len(beads)
            if total == 0:
                self.tree.insert("", tk.END, values=(matches, "—", "—", "—", losing_text))
            else:
                probs = [f"{(beads.count(c) / total) * 100:.0f}%" for c in choices]
                self.tree.insert("", tk.END, values=(matches, probs[0], probs[1], probs[2], total))

    def auto_train(self) -> None:
        """Вызывает метод тренировки _cmd_train из MatchGame на 500 игр (параметр команды train [games] пока захардкодим на 500)"""
        self._cancel_pending_ai()
        games_count = 500
        self.game._cmd_train(["train", str(games_count)])
        self.update_stats_table()
        self.start_new_game()
        messagebox.showinfo(
            self.gt("train_done_title"), self.gt("train_done_msg", games=games_count)
        )

    def reset_model(self) -> None:
        if messagebox.askyesno(self.gt("confirm_title"), self.gt("confirm_reset")):
            self.game.model.get_new_model(len(self.game.model.model) + 1)
            self.update_stats_table()
            self.start_new_game()

    def refresh_snapshots_list(self, select_name: Optional[str] = None) -> None:
        """Обновляет список сохранений в выпадающем меню."""
        states = self.game.model.get_states_list()
        self.snapshot_combo["values"] = states
        if select_name and select_name in states:
            self.snapshot_combo.set(select_name)
        elif states:
            self.snapshot_combo.set(states[0])
        else:
            self.snapshot_combo.set("")

    def save_snapshot(self) -> None:
        name = simpledialog.askstring(
            self.gt("save_title"), self.gt("save_prompt"), parent=self.root
        )
        if not name or not name.strip():
            return
        name = name.strip()
        if self.game.model.save_state(name):
            self.refresh_snapshots_list(select_name=name)
            messagebox.showinfo(self.gt("info_title"), self.game.t("saved_ok", name=name))
        else:
            messagebox.showerror(self.gt("err_title"), self.game.t("saved_err", name=name))

    def load_snapshot(self) -> None:
        name = self.snapshot_combo.get().strip()
        if not name:
            messagebox.showwarning(self.gt("err_title"), self.gt("err_no_select"))
            return
        if self.game.model.load_state(name):
            self.update_stats_table()
            self.start_new_game()
            messagebox.showinfo(self.gt("info_title"), self.game.t("loaded_ok", name=name))
        else:
            messagebox.showerror(self.gt("err_title"), self.game.t("loaded_err", name=name))

    def delete_snapshot(self) -> None:
        name = self.snapshot_combo.get().strip()
        if not name:
            messagebox.showwarning(self.gt("err_title"), self.gt("err_no_select"))
            return
        if not messagebox.askyesno(self.gt("confirm_title"), self.gt("confirm_del", name=name)):
            return
        if self.game.model.del_state(name):
            self.refresh_snapshots_list()
            messagebox.showinfo(self.gt("info_title"), self.game.t("deleted_ok", name=name))
        else:
            messagebox.showerror(self.gt("err_title"), self.game.t("deleted_err", name=name))


if __name__ == "__main__":
    root = tk.Tk()
    app = MatchesGUI(root, total_matches=15, lang="ru")
    root.mainloop()
