from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name: str, cost: int, rarity: str) -> None:
        super().__init__(name, cost, rarity)
        self.card_attack = 4
        self.card_health = 10

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state.get("mana")):
            return {
                    "card_played": self.name,
                    "mana_used": self.cost,
                    "effect": "Creature summoned to battlefield"
                    }
        else:
            return {"Error": "No enough mana"}

    def attack(self, target) -> dict:
        return {
                "attacker": self.name,
                "target": target,
                "damage": self.card_attack,
                "combat_type": "melee"
                }

    def defend(self, incoming_damage: int) -> dict:
        damage = incoming_damage - self.card_attack
        self.card_health -= damage
        return {
            "defender": self.name,
            "damage_taken": damage,
            "damage_blocked": incoming_damage - damage,
            "still_alive": self.card_health > 0
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        targets_num = 0
        for t in targets:
            targets_num += 1

        self.mana -= (targets_num * 2)
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": targets_num * 2
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack": self.card_attack,
            "health": self.card_health
        }

    def channel_mana(self, amount: int) -> dict:
        self.mana += amount
        return {
            "channeled": amount,
            "total_mana": self.mana
        }

    def get_magic_stats(self) -> dict:
        return {
                "attack": self.card_attack,
                "health": self.card_health,
                "mana": self.mana
                }
