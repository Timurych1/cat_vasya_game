from abc import ABC, abstractmethod
import math


class Unit(ABC):

    def __init__(self, strength, dexterity, constitution,
                 wisdom, intelligence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma

    @abstractmethod
    def calculate_max_health(self):
        pass

    @abstractmethod
    def calculate_damage(self):
        pass

    @abstractmethod
    def calculate_defense(self):
        pass


class Monster(Unit):

    def __init__(self, strength, dexterity, constitution,
                 wisdom, intelligence, charisma):
        super().__init__(strength, dexterity, constitution,
                         wisdom, intelligence, charisma)
        self.max_health = self.calculate_max_health()
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()

    def calculate_max_health(self):
        return math.floor(self.constitution * 8 + self.strength / 3)

    def calculate_damage(self):
        return math.floor(self.strength * 2 + self.constitution / 5)

    def calculate_defense(self):
        return math.floor(self.constitution * 1.2 + self.strength / 5)