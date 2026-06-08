from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine


print("\n=== DataDeck Game Engine ===\n")
print("Configuring Fantasy Card Game...")
factory = FantasyCardFactory()
strategy = AggressiveStrategy()
engine = GameEngine()
engine.configure_engine(factory, strategy)
print("Factory: FantasyCardFactory")
print(f"Strategy:  {strategy.get_strategy_name()}")
print(f"Available types:  {factory.get_supported_types()}")
print()

print("Simulating aggressive turn...")
hand = [
    factory.create_creature("dragon"),
    factory.create_artifact(),
    factory.create_spell()
    ]

total_h = 0
for h in hand:
    total_h += 1

count = 0
print("Hand:  [", end="")
for h in hand:
    print(f"{h.name} ({h.cost})", end="")
    if count < total_h - 1:
        print(", ", end="")
        count += 1
    else:
        print("]")

print()

turn_result = engine.simulate_turn()
print("Turn execution:")
print(f"Strategy:  {turn_result['strategy']}")
print(f"Actions:  {turn_result['actions']}")
print()

print("Game Report:")
print(turn_result["report"])
print()

print("Abstract Factory + Strategy Pattern:  Maximum flexibility achieved!")
