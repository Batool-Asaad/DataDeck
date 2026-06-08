from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    def __init__(self) -> None:
        self.strategy_name = "Aggressive Strategy"

    def execute_turn(self, hand: list, battlefield: list) -> dict:
        cards_played = []
        mana_used = 0
        damage_dealt = 0
        for card in hand:
            if mana_used + card.cost < 5:
                cards_played.append(card.name)
                mana_used += card.cost
                damage_dealt += card.cost
        for card in battlefield:
            damage_dealt += 1

        return {
            "cards_played": cards_played,
            "mana_used": mana_used,
            "targets_attacked": ['Enemy Player'],
            "damage_dealt": damage_dealt
        }

    def get_strategy_name(self) -> str:
        return self.strategy_name

    def prioritize_targets(self, available_targets: list) -> list:
        if "Enemy player" in available_targets:
            return ["Enemy player"] + [
                t for t in available_targets if t != "Enemy player"
            ]
        return available_targets
