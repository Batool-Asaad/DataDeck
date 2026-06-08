from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int,
                 rarity: str, ID: str, rating: int) -> None:
        super().__init__(name, cost, rarity)
        self.wins = 0
        self.losses = 0
        self.rating = rating
        self.attack_power = 2
        self.health = 10
        self.id = ID

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state.get("mana")):
            return {
                "card_played": self.name,
                "mana_used": self.cost,
                "effect": "Tournament card deployed"
            }
        else:
            return {"Error": "No enough mana"}

    def attack(self, target: str) -> dict:
        return {
                "attacker": self.name,
                "target": target,
                "damage_dealt": self.attack_power,
                }

    def defend(self, incoming_damage: int) -> dict:
        damage = incoming_damage - self.attack_power
        self.health -= damage
        return {
            "defender": self.name,
            "damage_taken": damage,
            "damage_blocked": incoming_damage - damage,
            "still_alive": self.health > 0
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack": self.attack_power,
            "health": self.health
        }

    def calculate_rating(self) -> int:
        return self.rating + (self.wins * 16) - (self.losses * 16)

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating = self.calculate_rating()

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.rating = self.calculate_rating()

    def get_rank_info(self) -> dict:
        return {
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses
        }

    def get_tournament_stats(self) -> dict:
        return {
            "ID": self.id,
            "name": self.name,
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses,
            "attack": self.attack_power,
            "health": self.health
            }
