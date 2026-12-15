# AI-matches - simplest console self-learning game
## Or reflections on the topic "How to create a neural network using matchboxes without a computer" ;)

Несложная консольная самообучамая игра в "спички". Игрок/компьютер каждым ходом может взять от одной до трёх спичек. 
Выигрывает взявший последнюю спичку. Игрок, делающий первый ход, выбирается случайно.

Игра реализует алгоритм обучения с подкреплением на основе классической концепции MENACE 
(Matchbox Educable Noughts and Crosses Engine) - машина из спичечных коробков авторства Дональда Мичи
https://en.wikipedia.org/wiki/Matchbox_Educable_Noughts_and_Crosses_Engine
В оригинальной идее - для игры в крестики-нолики, здесь реализация для игры в спички (Игра Баше).

### Requirements and startup:

* **Requirements:**    Python 3.6.x or higher, no third-party dependencies required
* **Project structure:**
  * `main.py` — a core module featuring an interface, a game loop, and command handling.
  * `mem.py` — a module for state storage, move selection logic, and model training (`MemModel`).
  * `gui.py` — a Tkinter GUI module (upd.2026-12-15). 

### Требования и запуск

* **Требования:** Python 3.6 или выше. Сторонние зависимости не требуются.
* **Структура проекта:**
  * `main.py` — основной модуль с интерфейсом, игровым циклом и управлением командами.
  * `mem.py` — модуль хранения состояний, логики выбора ходов и обучения модели (`MemModel`).
  * `gui.py` — модуль графического интерфейса (upd.2026-12-15). 

### Rules:

    There are a certain number of matches (default is **15**, can be changed using arg **-m** or **--matches**), 
    
    each player can take from **1 to 3** in one turn.
    
    The winner is the one who took the last match/matches. 
    
    The player who goes first is chosen randomly.


### Правила игры:

    На столе находится определенное количество спичек (по умолчанию — **15**, можно переопределить используя параметр **-m** или **--matches**), 
    
    за один ход игрок и ИИ по очереди берут от **1 до 3** спичек.
    
    Побеждает тот, кто заберет последнюю спичку (или последние спички).
    
    Право первого хода определяется случайным образом.

### Commands:

Avalaible commands:

| Command | Args | Description |
| :--- | :--- | :--- |
| `play` | `[learn \| nolearn]` | Start new game with self-learning (default) or without self-learning, parameter 'learn'|'nolearn' works like a toggle affecting subsequent games in session until it is changed again |
| `show` | — | Show the current model state (just for curiosity) |
| `list` | — | Show the list of saved model state's snapshots|
| `save` | `<name>` | Save current model state to snapshot with the specified name into the storage (f.e.: `save trained_v1`)|
| `load` | `<name>` | Loads model state snapshot with the specified name from storage (f.e.: `load trained_v1`)|
| `delete` | `<name>` | Delete model state snapshot with the specified name from storage|
| `clear` | — | Reset current model state to defaults |
| `lang` | `[ru \| en]` | Switch the language (f.e.: `lang en`) |
| `train` | `[games]` | Self-training in games against itself (default: 500 games) |
| `help` | — | Show this command list |
| `exit` | — | Exit the program |

### Список консольных команд:

В главном меню доступны следующие команды:

| Команда | Аргументы | Описание |
| :--- | :--- | :--- |
| `play` | `[learn \| nolearn]` | Начать новую партию. Необязательный параметр переключает режим самообучения для текущей и всех последующих игр в сессии (по умолчанию `learn` включен). |
| `show` | — | Вывести таблицу текущего состояния модели: вероятность выбора каждого хода (в %) и общее количество «бусин» для каждого остатка спичек. |
| `list` | — | Показать список всех сохраненных снимков (состояний) обученной модели. |
| `save` | `<имя>` | Сохранить текущее состояние модели в хранилище под указанным именем (например: `save trained_v1`). |
| `load` | `<имя>` | Загрузить ранее сохраненное состояние модели из хранилища (например: `load trained_v1`). |
| `delete` | `<имя>` | Удалить сохраненный снимок модели из хранилища (требует подтверждения `y`). |
| `clear` | — | Сбросить текущую модель к начальным (необученным) настройкам (требует подтверждения `y`). |
| `lang` | `[ru \| en]` | Переключить язык интерфейса «на лету» (например: `lang en`). |
| `train` | `[games]` | Самообучение в игре против самого себя (по умолчанию: 500 игр). |
| `help` | — | Вывести встроенную справку по всем доступным командам. |
| `exit` | — | Завершить работу программы (также поддерживается выход по `Ctrl+C`). |


![Console Interface](screenshot/console_game.png)

## Update 2026-12-15:

- Add simple GUI Tkinter module (created with help of another AI) 

- Добавлен простой модуль GUI на Tkinter (создан при помощи и подсказках другого AI)

![New GUI Interface](screenshot/gui_game.png)
