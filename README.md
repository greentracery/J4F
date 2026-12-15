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

### Requirements:

    - python 3.6.x or higher

### Rules:

    There are a certain number of matches, each player can take from 1 to 3 in one turn.
    
    The winner is the one who took the last match/matches. 
    
    The player who goes first is chosen randomly.
    
