from abc import ABC, abstractmethod
import math

class Spell(ABC):

    def __init__(self, name, damage, mana_cost):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    @abstractmethod
    def cast(self):
        pass


class Fireball(Spell):

    def __init__(self):
        super().__init__("Огненный шар", 35, 15)

    def cast(self):
        return self.damage


class IceLance(Spell):

    def __init__(self):
        super().__init__("Ледяное копьё", 25, 10)

    def cast(self):
        return self.damage


class LightningBolt(Spell):

    def __init__(self):
        super().__init__("Удар молнии", 40, 20)

    def cast(self):
        return self.damage

class Unit(ABC):

    def __init__(self, strength, dexterity, constitution,
                 wisdom, intelligence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma
        self.spells = []
        self.mana = 0

    @abstractmethod
    def calculate_max_health(self):
        pass

    @abstractmethod
    def calculate_damage(self):
        pass

    @abstractmethod
    def calculate_defense(self):
        pass
    def add_spell(self, spell):
        self.spells.append(spell)

    def cast_spell(self, index):
        if index < 0 or index >= len(self.spells):
            raise IndexError("Неверный индекс заклинания")

        spell = self.spells[index]
        if self.mana < spell.mana_cost:
            raise ValueError("Недостаточно маны для заклинания")

        self.mana -= spell.mana_cost
        return spell.cast()

class Character(Unit):

    VALID_CLASSES = ('warrior', 'mage', 'hunter')

    def __init__(self, strength, dexterity, constitution,
                 wisdom, intelligence, charisma, character_class):
        super().__init__(strength, dexterity, constitution,
                         wisdom, intelligence, charisma)

        if character_class not in self.VALID_CLASSES:
            raise ValueError(
                f"Неверный класс персонажа. "
                f"Допустимы: {', '.join(self.VALID_CLASSES)}"
            )

        self.character_class = character_class
        self.max_health = self.calculate_max_health()
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
        self.max_mana = self.calculate_max_mana()
        self.mana = self.max_mana

    def calculate_max_health(self):
        return math.floor(self.constitution * 10 + self.strength / 2)

    def calculate_damage(self):
        if self.character_class == 'warrior':
            return math.floor(self.strength * 2.2
                              + self.constitution / 3)
        if self.character_class == 'mage':
            return math.floor(self.intelligence * 2.5
                              + self.wisdom / 2)
        if self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.9
                              + self.strength / 3)
        return 0

    def calculate_defense(self):
        if self.character_class == 'warrior':
            return math.floor(self.constitution * 1.8
                              + self.strength / 4)
        if self.character_class == 'mage':
            return math.floor(self.wisdom * 1.3
                              + self.intelligence / 6)
        if self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.6
                              + self.constitution / 5)
        return 0
    
    def calculate_max_mana(self):
        if self.character_class == 'warrior':
            return math.floor(self.intelligence
                              + self.strength / 2)
        if self.character_class == 'mage':
            return math.floor(self.intelligence * 3
                              + self.wisdom)
        if self.character_class == 'hunter':
            return math.floor(self.dexterity * 1.5
                              + self.wisdom / 2)
        return 0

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