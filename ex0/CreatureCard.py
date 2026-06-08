from ex0.Card import Card


class NegativeValueError(Exception):
    pass


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        if attack < 0:
            raise NegativeValueError("attack should be positive integer")

        if health < 0:
            raise NegativeValueError("health should be positive integer")

        self.attack = attack
        self.health = health
        self.type = "Creature"

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state.get("mana")):
            self.mana -= self.cost
            return {
                    "card_played": self.name,
                    "mana_used": self.cost,
                    "effect": "Creature summoned to battlefield"
                    }
        else:
            return {"Error": "No enough mana"}

    def attack_target(self, target) -> dict:
        return {
            "attacker": self.name,
            "target": target,
            "damage_dealt": self.attack,
            "combat_resolved": True
        }

    def get_card_info(self) -> dict:
        return {
            "name": self.name,
            "cost": self.cost,
            "rarity": self.rarity,
            "type": "Creature",
            "attack": self.attack,
            "health": self.health
        }
