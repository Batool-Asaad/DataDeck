from ex1.Deck import Deck
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex0.CreatureCard import CreatureCard


print("\n=== DataDeck Deck Builder ===\n")
print("Building deck with different card types...")
card1 = SpellCard("Lightning Bolt", 2, "Legendary", "damage")
card2 = ArtifactCard("Mana Crystal", 1, "Legendary",
                     10, "Permanent: +1 mana per turn")
card3 = CreatureCard("Fire Dragon", 3, "Legendary", 7, 5)

Deck_Manager = Deck()
Deck_Manager.add_card(card1)
Deck_Manager.add_card(card2)
Deck_Manager.add_card(card3)
print(f"Deck stats: {Deck_Manager.get_deck_stats()}")
print()
print("Drawing and playing cards:")
print()
game_state = {"mana": 10}

while True:
    try:
        card = Deck_Manager.draw_card()
    except IndexError:
        break
    print(f"Drew: {card.name} ({card.type})")
    print(f"Play result: {card.play(game_state)}")
    print()

print("Polymorphism in action: Same interface, different card behaviors!")
