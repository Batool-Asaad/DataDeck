from ex0.Card import Card
from enum import Enum


class Effects(Enum):
    HEAL = "heal"
    BUFF = "buff"
    DAMAGE = "damage"
    DEBUFF = "debuffi"


class SpellCard(Card):

    def __init__(self, name: str, cost: int, rarity: str,
                 effect_type: Effects) -> None:
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self.type = "Spell"

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state.get("mana")):
            game_state["mana"] = game_state.get("mana") - self.cost
            effect_data = {Effects.DAMAGE.value: "Deal 3 damage to target",
                           Effects.HEAL.value: "Restore 3 health",
                           Effects.BUFF.value: "Reduce enemy stats"}

            return {
                "card_played": self.name,
                "mana_used": self.cost,
                "effect": effect_data[self.effect_type]
            }
        else:
            return {"Error": "No enough mana"}

    def resolve_effect(self, targets: list) -> dict:
        effects_result = {}
        for t in targets:
            effects_result[t.name] = self.effect
        return effects_result
