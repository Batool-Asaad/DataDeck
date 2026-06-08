from abc import ABC, abstractmethod


class UnknownEffectError(Exception):
    pass


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str) -> None:
        self.name = name
        self.cost = cost
        self.rarity = rarity
        self.mana = 6

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        pass

    def get_card_info(self) -> dict:
        return {
            "name": self.name,
            "cost": self.cost,
            "rarity": self.rarity,
            "type": "Creature"
        }

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost
