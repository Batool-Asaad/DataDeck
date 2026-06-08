from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def __init__(self) -> None:
        self.factory = None
        self.strategy = None

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy

    def simulate_turn(self) -> dict:
        hand = [
            self.factory.create_creature("dragon"),
            self.factory.create_artifact(),
            self.factory.create_spell()
        ]
        hand_len = 0
        for i in hand:
            hand_len += 1
        battlefield = []
        actions = self.strategy.execute_turn(hand, battlefield)

        report = {
                "turns_simulated": 1,
                "strategy_used": self.strategy.get_strategy_name(),
                "total_damage": actions["damage_dealt"],
                "cards_created": hand_len
        }

        return {
            "strategy": self.strategy.get_strategy_name(),
            "actions": actions,
            "report": report
            }

    def get_engine_status(self) -> dict:
        return {
            "factory": "FantasyCardFactory",
            "Strategy": self.strategy.get_strategy_name()
        }
