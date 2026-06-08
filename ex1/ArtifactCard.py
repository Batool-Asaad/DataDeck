from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 durability: int, effect: str) -> None:
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect
        self.type = "Artifact"

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state.get("mana")):
            return {
                "card_played": self.name,
                "mana_used": self.cost,
                "effect": self.effect
            }
        else:
            return {"Error": "No enough mana"}

    def activate_ability(self) -> dict:
        return {
            "artifact": self.name,
            "effect": self.effect,
            "durability": self.durability,
            "activated": True
        }
