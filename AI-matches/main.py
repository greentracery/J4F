# J4F - "Just For Fun", or "5-minute evening projects"
# AI-matches console game, or how to create a neural network using matchboxes without a computer ;)
# Homepage: https://github.com/greentracery/J4F
# Requirements:
# - python 3.6.x or higher
#

import random
import sys
import argparse
from typing import Callable, Dict, List
from mem import MemModel

MESSAGES: Dict[str, Dict[str, str]] = {
    "en": {
        "intro": (
            "\n# Welcome to AI-matches - simplest console self-learning game!\n"
            "# Rules: there are a certain number of matches,\n"
            "#        each player can take from 1 to 3 in one turn.\n"
            "# The winner is the one who took the last match/matches.\n"
            "# The player who goes first is chosen randomly.\n"
        ),
        "help": (
            "\n# Command's Help:\n#\n"
            "# 1. play [learn | nolearn] - start new game with or without self-learning\n"
            "# 2. list - show the list of saved model state snapshots\n"
            "# 3. load <name> - load model state snapshot from storage\n"
            "# 4. save <name> - save current model state snapshot to storage\n"
            "# 5. delete <name> - delete model state snapshot from storage\n"
            "# 6. show - show the current model state probabilities\n"
            "# 7. clear - reset current model state to defaults\n"
            "# 8. lang [ru | en] - change interface language\n"
            "# 9. train [games] - self-train AI against itself (default: 500 games)\n"
            "# 10. help - show this command list\n"
            "# 11. exit - exit the program\n"
        ),
        "prompt_cmd": "Enter command (or type 'help' for commands list): ",
        "unknown_cmd": "Unknown command '{cmd}'",
        "goodbye": "#### Thank You! Good Bye! ####",
        "empty_states": "States list is empty.",
        "loaded_ok": "Model state '{name}' was loaded successfully.",
        "loaded_err": "Error: model state '{name}' was not loaded.",
        "saved_ok": "Model state '{name}' was saved successfully.",
        "saved_err": "Error: model state '{name}' was not saved.",
        "deleted_ok": "Model state '{name}' was deleted successfully.",
        "deleted_err": "Error: model state '{name}' was not deleted.",
        "no_name": "Model state name is not set. Use command 'list' to see available states.",
        "confirm_del": "Are you sure you want to delete '{name}'? (y/n): ",
        "confirm_clear": "Are you sure you want to reset the model? (y/n): ",
        "done": "Done!",
        "prompt_turn": "Enter your choice {choices}: ",
        "invalid_turn": "Invalid move. Choose from {choices}, not exceeding {n} matches.",
        "start_game": "#### START NEW GAME {mode} ####",
        "mode_learn": "WITH SELF-LEARNING",
        "mode_nolearn": "WITHOUT SELF-LEARNING",
        "matches_count": "We have {n} matches: ",
        "first_ai": "...the first turn is mine.",
        "first_player": "...the first turn is yours.",
        "ai_choice": "My choice is: {j}",
        "ai_surrender": "I know you can win on next turn. Congratulations!\n(It doesn't matter anymore, but I'll take 1 match)",
        "matches_left": "{n} matches left: ",
        "you_win": "You took the last matches, so... YOU WIN!",
        "you_lose": "I took the last matches, so... YOU LOSE.",
        "tbl_matches": "Matches",
        "tbl_take": "Take {v}",
        "tbl_total": "Total beads",
        "tbl_losing": "0 (losing position)",
        "lang_changed": "Language switched to English.",
        "lang_invalid": "Available languages: 'en', 'ru'. Example: lang ru",
        "train_start": "Starting self-training for {games} games...",
        "train_done": "Training complete! Games played: {games}.",
        "train_invalid": "Invalid games count. Enter a positive integer (e.g., 'train 500').",
    },
    "ru": {
        "intro": (
            "\n# Добро пожаловать в AI-matches — консольную самообучающуюся игру!\n"
            "# Правила: есть определенное количество спичек,\n"
            "#          за один ход каждый игрок может взять от 1 до 3 спичек.\n"
            "# Побеждает тот, кто заберет последнюю спичку/спички.\n"
            "# Право первого хода определяется случайным образом.\n"
        ),
        "help": (
            "\n# Справка по командам:\n#\n"
            "# 1. play [learn | nolearn] - начать игру с обучением или без него\n"
            "# 2. list - показать список сохраненных состояний модели\n"
            "# 3. load <имя> - загрузить состояние модели из хранилища\n"
            "# 4. save <имя> - сохранить текущее состояние модели\n"
            "# 5. delete <имя> - удалить сохраненное состояние модели\n"
            "# 6. show - показать текущее состояние модели (вероятности ходов)\n"
            "# 7. clear - сбросить текущую модель к начальным настройкам\n"
            "# 8. lang [ru | en] - сменить язык интерфейса\n"
            "# 9. train [кол-во] - самообучение ИИ против самого себя (по умолчанию: 500 игр)\n"
            "# 10. help - показать этот список команд\n"
            "# 11. exit - выйти из программы\n"
        ),
        "prompt_cmd": "Введите команду (или 'help' для просмотра списка команд): ",
        "unknown_cmd": "Неизвестная команда '{cmd}'",
        "goodbye": "#### Спасибо за игру! До свидания! ####",
        "empty_states": "Список сохранений пуст.",
        "loaded_ok": "Состояние модели '{name}' успешно загружено.",
        "loaded_err": "Ошибка: не удалось загрузить состояние '{name}'.",
        "saved_ok": "Состояние модели '{name}' успешно сохранено.",
        "saved_err": "Ошибка: не удалось сохранить состояние '{name}'.",
        "deleted_ok": "Состояние модели '{name}' успешно удалено.",
        "deleted_err": "Ошибка: не удалось удалить состояние '{name}'.",
        "no_name": "Не указано имя сохранения. Используйте 'list' для просмотра доступных.",
        "confirm_del": "Вы уверены, что хотите удалить '{name}'? (y/n): ",
        "confirm_clear": "Вы уверены, что хотите сбросить модель? (y/n): ",
        "done": "Готово!",
        "prompt_turn": "Ваш ход {choices}: ",
        "invalid_turn": "Неверный ход. Выберите из {choices}, но не больше {n} спичек.",
        "start_game": "#### НАЧАЛО НОВОЙ ИГРЫ ({mode}) ####",
        "mode_learn": "С САМООБУЧЕНИЕМ",
        "mode_nolearn": "БЕЗ САМООБУЧЕНИЯ",
        "matches_count": "На столе {n} спичек: ",
        "first_ai": "...первый ход за мной.",
        "first_player": "...первый ход за вами.",
        "ai_choice": "Мой выбор: {j}",
        "ai_surrender": "Я знаю, что вы выиграете следующим ходом. Поздравляю!\n(Это уже не имеет значения, но я возьму 1 спичку)",
        "matches_left": "Осталось спичек ({n}): ",
        "you_win": "Вы забрали последние спички... ВЫ ПОБЕДИЛИ!",
        "you_lose": "Я забрал последние спички... ВЫ ПРОИГРАЛИ.",
        "tbl_matches": "Спичек",
        "tbl_take": "Взять {v}",
        "tbl_total": "Всего бусин",
        "tbl_losing": "0 (проигрышная)",
        "lang_changed": "Язык изменен на русский.",
        "lang_invalid": "Доступные языки: 'en', 'ru'. Пример: lang en",
        "train_start": "Запуск самообучения на {games} играх...",
        "train_done": "Обучение завершено! Сыграно партий: {games}.",
        "train_invalid": "Некорректное количество игр. Укажите целое положительное число (например: 'train 500').",
    },
}


class MatchGame:
    def __init__(self, matches_count: int = 15, lang: str = "ru") -> None:
        ## Инициализируем на matches_count + 1, чтобы в модели были ключи 1..matches_count
        self.model: MemModel = MemModel(matches_count + 1) 
        self.learning: bool = True
        self.lang: str = lang if lang in MESSAGES else "en"
        
        self.commands: Dict[str, Callable[[List[str]], None]] = { ## Диспетчер команд
            "exit": self._cmd_exit,
            "help": self._cmd_help,
            "show": self._cmd_show,
            "clear": self._cmd_clear,
            "list": self._cmd_list,
            "load": self._cmd_load,
            "save": self._cmd_save,
            "delete": self._cmd_delete,
            "play": self._cmd_play,
            "lang": self._cmd_lang,
            "train": self._cmd_train,
        }

    def t(self, key: str, **kwargs: object) -> str:
        """Возвращает локализованную строку по ключу."""
        return MESSAGES[self.lang][key].format(**kwargs)

    def run(self) -> None:
        """Основной игровой цикл."""
        print(self.t("intro"))
        try:
            while True:
                cmd = self._get_command()
                self.commands[cmd[0]](cmd)
        except KeyboardInterrupt:
            print()
            self._cmd_exit([])

    def _get_command(self) -> List[str]:
        """ Ждем команду от пользователя """
        while True:
            raw = input(self.t("prompt_cmd")).strip()
            if not raw:
                continue
            parts = raw.split()
            parts[0] = parts[0].lower()
            if parts[0] in self.commands:
                return parts
            print(self.t("unknown_cmd", cmd=raw))

    def _cmd_exit(self, _: List[str]) -> None:
        """ Сказать "спасибо" и выйти вон """
        print(self.t("goodbye"))
        sys.exit(0)

    def _cmd_help(self, _: List[str]) -> None:
        """ Отобразить справку по командам """
        print(self.t("help"))

    def _cmd_lang(self, cmd: List[str]) -> None:
        """ Выбрать один из доступных [en, ru] языков """
        if len(cmd) > 1 and cmd[1].lower() in MESSAGES:
            self.lang = cmd[1].lower()
            print(self.t("lang_changed"))
        else:
            print(self.t("lang_invalid"))

    def _cmd_list(self, _: List[str]) -> None:
        """ Список сохраненных состояний модели """
        states = self.model.get_states_list()
        if states:
            for idx, state in enumerate(states, 1):
                print(f"{idx}. {state}")
        else:
            print(self.t("empty_states"))

    def _cmd_load(self, cmd: List[str]) -> None:
        """ Загрузить состояние модели из сохраненных """
        if len(cmd) < 2:
            print(self.t("no_name"))
            return
        name = cmd[1]
        if self.model.load_state(name):
            print(self.t("loaded_ok", name=name))
        else:
            print(self.t("loaded_err", name=name))

    def _cmd_save(self, cmd: List[str]) -> None:
        """ Сохранить текущее состояние модели """
        if len(cmd) < 2:
            print(self.t("no_name"))
            return
        name = cmd[1]
        if self.model.save_state(name):
            print(self.t("saved_ok", name=name))
        else:
            print(self.t("saved_err", name=name))

    def _cmd_delete(self, cmd: List[str]) -> None:
        """ Удалить сохраненное состояние модели """
        if len(cmd) < 2:
            print(self.t("no_name"))
            return
        name = cmd[1]
        confirm = input(self.t("confirm_del", name=name)).strip().lower()
        if confirm != "y":
            return
        if self.model.del_state(name):
            print(self.t("deleted_ok", name=name))
        else:
            print(self.t("deleted_err", name=name))

    def _cmd_clear(self, _: List[str]) -> None:
        """ Очистить (сбросить) все параметры модели """
        confirm = input(self.t("confirm_clear")).strip().lower()
        if confirm == "y":
            self.model.get_new_model(len(self.model.model) + 1)
            print(self.t("done"))

    def _cmd_show(self, _: List[str]) -> None:
        """ Показать текущие параметры модели и вероятности ходов """
        choices = self.model.default_values
        
        header_cols: List[str] = []
        for v in choices:
            col_text = self.t("tbl_take", v=v)
            header_cols.append(f"{col_text:<10}")
        
        take_headers = " | ".join(header_cols)
        matches_hdr = self.t("tbl_matches")
        total_hdr = self.t("tbl_total")
        
        header = f"{matches_hdr:<8} | {take_headers} | {total_hdr}"
        print(header)
        print("-" * len(header))
        
        dash = "—"
        empty_cols = " | ".join([f"{dash:<10}" for _ in choices])
        losing_text = self.t("tbl_losing")

        for matches, beads in self.model.model.items():
            total = len(beads)
            if total == 0:
                print(f"{matches:<8} | {empty_cols} | {losing_text}")
                continue
            
            probs: List[str] = []
            for choice in choices:
                percent = (beads.count(choice) / total) * 100
                pct_str = f"{percent:5.1f}%"
                probs.append(f"{pct_str:<10}")
            
            probs_str = " | ".join(probs)
            print(f"{matches:<8} | {probs_str} | {total}")

    def _get_turn_value(self, remaining_matches: int) -> int:
        """ Получить значение хода игрока """
        choices = self.model.default_values
        while True:
            raw = input(self.t("prompt_turn", choices=choices)).strip()
            if raw.isdigit():
                val = int(raw)
                if val in choices and val <= remaining_matches:
                    return val
            print(self.t("invalid_turn", choices=choices, n=remaining_matches))

    def _cmd_play(self, cmd: List[str]) -> None:
        """ Старт процесса игры """
        if len(cmd) > 1:
            mode_arg = cmd[1].lower()
            if mode_arg == "nolearn":
                self.learning = False
            elif mode_arg == "learn":
                self.learning = True
        
        mode_str = self.t("mode_learn") if self.learning else self.t("mode_nolearn")
        print(self.t("start_game", mode=mode_str))

        n = len(self.model.model)
        print(self.t("matches_count", n=n), "|" * n)

        ai_turn = random.choice([True, False])
        print(self.t("first_ai") if ai_turn else self.t("first_player"))
        
        while n > 0:
            if ai_turn:
                j = self.model.choice(n)
                if j != 0:
                    print(self.t("ai_choice", j=j))
                else:
                    print(self.t("ai_surrender"))
                    j = 1
            else:
                j = self._get_turn_value(n)

            n -= j
            print(self.t("matches_left", n=n), "|" * n)
            ai_turn = not ai_turn
        
        if ai_turn:
            print(self.t("you_win"))
            if self.learning:
                self.model.punishment()
        else:
            print(self.t("you_lose"))
            if self.learning:
                self.model.encouragement()

        self.model.clear_steps()
        
    def _cmd_train(self, cmd: List[str]) -> None:
        """ Самообучение модели (на играх с собой, по умолчанию 500) """
        games = 500
        if len(cmd) > 1:
            if cmd[1].isdigit() and int(cmd[1]) > 0:
                games = int(cmd[1])
            else:
                print(self.t("train_invalid"))
                return
        
        print(self.t("train_start", games=games))
        choices = self.model.default_values
        
        ## MemModel записывает в историю ходов все вызовы model.choice(n) за одну партию, 
        ## при игре против самого себя нельзя просто вызывать choice() 
        ## для обоих виртуальных игроков в одном экземпляре - 
        ## во время тренировки второй "виртуальный игрок" делает случайные (random.choice) допустимые ходы.
        ## Пусть будет так -  считаем что второй игрок просто тупой ;)
        for _ in range(games):
            n = len(self.model.model)
            ai_turn = random.choice([True, False])

            while n > 0:
                if ai_turn:
                    j = self.model.choice(n)
                    if j == 0:
                        j = 1
                else:
                    ## Ход виртуального спарринг-партнера
                    valid_moves = [c for c in choices if c <= n]
                    j = random.choice(valid_moves)
                
                n -= j
                ai_turn = not ai_turn
                
            ## ai_turn == True означает, что последний ход сделал виртуальный спарринг-партнер (ИИ проиграл)
            if ai_turn:
                self.model.punishment()
            else:
                self.model.encouragement()
            
            self.model.clear_steps()

        print(self.t("train_done", games=games))

def parse_args() -> argparse.Namespace:
    """ Параметры запуска: 
        -m (--matches): число спичек (по умолчанию 15), 
        -l (--lang): язык [ru, en]
    """
    parser = argparse.ArgumentParser(description="AI-Matches (MENACE RL) console game")
    parser.add_argument(
        "-m", "--matches",
        type=int,
        default=15,
        help="Initial number of matches (default: 15)"
    )
    parser.add_argument(
        "-l", "--lang",
        choices=["ru", "en"],
        default=None,
        help="Interface language: 'ru' or 'en'"
    )
    return parser.parse_args()

def select_initial_language() -> str:
    """ Выбираем язык, если не передан параметром при запуске """
    while True:
        choice = input("Select language / Выберите язык (en / ru) [ru]: ").strip().lower()
        if not choice:
            return "ru"
        if choice in MESSAGES:
            return choice
        print("Invalid input. Please enter 'en' or 'ru'.")


if __name__ == "__main__":
    args = parse_args()
    matches = args.matches if args.matches > 3 else 15
    selected_lang = args.lang if args.lang else select_initial_language()
    game = MatchGame(matches_count=matches, lang=selected_lang)
    game.run()
