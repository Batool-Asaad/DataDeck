from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main():

    print("\n=== DataDeck Tournament Platform ===\n")
    print("Registering Tournament Cards...\n")
    platform = TournamentPlatform()
    cards = [TournamentCard("Fire Dragon", 4, "rar", "dragon_001", 1200),
             TournamentCard("Ice Wizard", 1, "rar", "wizard_001", 1150)]

    for card in cards:
        platform.register_card(card)

    print("Creating tournament match...")
    match_result = platform.create_match(cards[0].id, cards[1].id)
    print(f"Match result: {match_result}")
    print()
    print("Tournament Leaderboard:")
    leaderboard = platform.get_leaderboard()
    for card in leaderboard:
        print(card)

    print()

    print(f"Platform Report:\n{platform.generate_tournament_report()}")
    print()
    print("=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
