# J4F - "Just For Fun", or "5-minute evening projects"
# AI-matches console game, or how to create a neural network using matchboxes without a computer ;)
# Homepage: https://github.com/greentracery/J4F
# Requirements:
# - python 3.6.x or higher
#

import random
import shelve
from typing import Dict, List, Optional, Tuple

class MemModel:
    def __init__(self, n: int = 15, datafile: str = "model.data"):
        """ По умолчанию 14 элементов (нумерация с 1)."""
        self.datafile = datafile
        self.default_values = (1, 2, 3)
        self.steps: List[Tuple[int, int]] = []
        self.model: Dict[int, List[int]] = {}
        self.get_new_model(n)

    def get_new_model(self, n: int) -> Dict[int, List[int]]:
        """ Чистая модель: в каждой ячейке только допустимые для данного остатка ходы."""
        self.model = {
            i: [v for v in self.default_values if v <= i]
            for i in range(1, n)
        }
        return self.model

    def save_step(self, model_key: int, out_value: int) -> None:
        """ Сохраняем для каждого шага входное значение, выбранное значение """
        self.steps.append((model_key, out_value))

    def clear_steps(self) -> None:
        """ Очищаем сохраненную последовательность шагов """
        self.steps.clear()

    def encouragement(self) -> None:
        """ Поощрение: добавляем копии удачных ходов."""
        for key, value in self.steps:
            self.model[key].append(value)
        self.clear_steps()

    def punishment(self) -> None:
        """ Наказание: удаляем последний неудачный ход (если он еще есть в ячейке)."""
        while self.steps:
            key, value = self.steps.pop()
            if value in self.model[key]:
                self.model[key].remove(value)
                break
        self.clear_steps()

    def choice(self, input_value: int) -> int:
        """ Выбор выходного значения """
        if input_value not in self.model:
            raise ValueError(f"Value {input_value} out of range")

        options = self.model[input_value]
        if not options:
            return 0
        
        out_value = random.choice(options)
        self.save_step(input_value, out_value)
        return out_value

    def load_state(self, state_name: str) -> Optional[Dict[int, List[int]]]:
        """ Загружаем сохраненное состояние модели из файла """
        try:
            with shelve.open(self.datafile) as model_states:
                self.model = model_states[state_name]
                return self.model
        except (KeyError, OSError):
            return None

    def save_state(self, state_name: str) -> bool:
        """ Cохраняем состояние модели в файл """
        try:
            with shelve.open(self.datafile) as model_states:
                model_states[state_name] = self.model
                return True
        except OSError:
            return False

    def get_states_list(self) -> List[str]:
        """ Список сохраненных состояний """
        try:
            with shelve.open(self.datafile) as model_states:
                return list(model_states.keys())
        except OSError:
            return []

    def del_state(self, state_name: str) -> bool:
        """ Удаляем сохраненное состояние из файла """
        try:
            with shelve.open(self.datafile) as model_states:
                if state_name in model_states:
                    del model_states[state_name]
                    return True
                return False
        except OSError:
            return False
