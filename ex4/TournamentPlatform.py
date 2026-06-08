from ex4.TournamentCard import TournamentCard


class TournamentPlatform:
    def __init__(self) -> None:
        self.cards = []
        self.matches_played = 0

    def register_card(self, card: TournamentCard) -> str:
        self.cards.append(card)
        ret = f"{card.name} (ID: {card.id})\n"
        ret += "- Interfaces: [Card, Combatable, Rankable]\n"
        ret += f"- Rating: {card.rating}\n"
        ret += f"- Record: {card.wins}-{card.losses}\n"

        return ret

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        card1 = None
        card2 = None
        for card in self.cards:
            if card.id == card1_id:
                card1 = card
                break
        if card1 is None:
            return {"Error": f"no card with ID {card1_id}"}
        for card in self.cards:
            if card.id == card2_id:
                card2 = card
                break
        if card2 is None:
            return {"Error": f"no card with ID {card2_id}"}

        self.matches_played += 1
        player1_status = {"mana": card1.mana}
        player2_status = {"mana": card2.mana}

        card1.play(player2_status)
        card1.attack(card1.name)
        card1.defend(card2.cost)

        card2.play(player1_status)
        card2.attack(card1.name)
        card2.defend(card1.cost)

        if card1.rating > card2.rating:
            card1.update_wins(1)
            card2.update_losses(1)
            return {
                    "winner": card1.id,
                    "loser": card2.id,
                    "winner_rating": card1.rating,
                    "loser_rating": card2.rating
                    }

        elif card1.rating < card2.rating:
            card2.update_wins(1)
            card1.update_losses(1)
            return {
                "winner": card2.id,
                "loser": card1.id,
                "winner_rating": card2.rating,
                "loser_rating": card1.rating
                }
        else:
            return {
                "winner": "no one",
                "loser": "no one",
                "winner_rating": "no one",
                "loser_rating": "no one"
                }

    def get_leaderboard(self) -> list:
        count = 1
        ret = []
        for card in self.cards:
            r = f"{count}. {card.name} - Rating: {card.rating}"
            r += f" ({card.wins}-{card.losses})"
            ret.append(r)
            count += 1
        return ret

    def generate_tournament_report(self) -> dict:
        total_cards = 0
        total_rating = 0
        avg_rating = 0

        for card in self.cards:
            total_cards += 1
            total_rating += card.rating
        avg_rating = total_rating / total_cards

        return {
            "total_cards": total_cards,
            "matches_played": self.matches_played,
            "avg_rating": avg_rating,
            "platform_status": "active"
        }
