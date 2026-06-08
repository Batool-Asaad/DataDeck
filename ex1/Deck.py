from ex0.Card import Card
import random


class Deck:
    Cards_list: Card = []

    def add_card(self, card: Card) -> None:
        self.Cards_list.append(card)
        self.total_cards = 0
        self.creatures_count = 0
        self.spells_count = 0
        self.artifacts_count = 0

    def remove_card(self, card_name: str) -> bool:
        for card in self.Cards_list:
            if card.name == card_name:
                self.Cards_list.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        random.shuffle(self.Cards_list)

    def draw_card(self) -> Card:
        if not self.Cards_list:
            raise IndexError("The deck is empty!")
        return self.Cards_list.pop(0)

    def get_deck_stats(self) -> dict:
        total_cost = 0
        total_cards = 0
        for card in self.Cards_list:
            if card.type == "Creature":
                self.creatures_count += 1

            elif card.type == "Spell":
                self.spells_count += 1

            elif card.type == "Artifact":
                self.artifacts_count += 1

            total_cards += 1
            total_cost += card.cost
        avg_cost = total_cost / total_cards

        return {
            "total_cards": total_cards,
            "creatures": self.creatures_count,
            "spells": self.spells_count,
            "artifacts": self.artifacts_count,
            "avg_cost": avg_cost
            }
