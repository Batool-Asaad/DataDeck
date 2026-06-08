from ex0.CreatureCard import CreatureCard

print("\n=== DataDeck Card Foundation ===\n")
print("Testing Abstract Base Class Design:\n")

print("CreatureCard Info:")
card = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
print(card.get_card_info())
print()
print("Playing Fire Dragon with 6 mana available:")
print(f"Playable: {card.is_playable(card.mana)}")
game_state = {"mana": card.mana}
print(f"Play result: {card.play(game_state)}")
print()
print("Fire Dragon attacks Goblin Warrior:")
print(f"Attack result: {card.attack_target("Goblin Warrior")}")
print()
print(f"Testing insufficient mana ({card.mana} available):")
print(f"Playable: {card.is_playable(card.mana)}")
print()
print("Abstract pattern successfully demonstrated!")
