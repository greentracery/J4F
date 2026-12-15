# J4F - "Just For Fun", or "5-minute evening projects"

Свалка черновиков, экспериментов, мелких наработок и прочего.

## 1. AI-matches - simplest console self-learning game, 
or reflections on the topic "How to create a neural network using matchboxes without a computer" ;)

Несложная консольная самообучамая игра в "спички". Игрок/компьютер каждым ходом может взять от одной до трёх спичек. 
Выигрывает взявший последнюю спичку. Игрок, делающий первый ход, выбирается случайно. 

Игра реализует алгоритм обучения с подкреплением на основе классической концепции MENACE 
(Matchbox Educable Noughts and Crosses Engine) - машина из спичечных коробков авторства Дональда Мичи
https://en.wikipedia.org/wiki/Matchbox_Educable_Noughts_and_Crosses_Engine
В оригинальной идее - для игры в крестики-нолики, здесь реализация для игры в спички (Игра Баше).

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
    
### Update 2026-12-15:

- Add simple GUI

- Добавлен простой GUI 

![New GUI Interface](AI-matches/screenshot/gui_game.png)
