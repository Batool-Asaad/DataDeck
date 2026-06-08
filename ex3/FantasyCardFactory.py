from ex3.CardFactory import CardFactory
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard


class FantasyCardFactory(CardFactory):
    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power == "Dragon":
            return CreatureCard("Fire Dragon", 5, "rar", 3, 7)
        return CreatureCard("Goblin Warrior", 2, "rar", 3, 7)

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        return SpellCard("Lightning Bolt", 3, "rar", "damage")

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        return ArtifactCard("Mana Crystal", 2, "rar",
                            4, "Permanent: +1 mana per turn")

    def create_themed_deck(self, size: int) -> dict:
        i = 0
        creature_cards = []
        artifact_cards = []
        spell_cards = []
        while i < size:
            if i % 2 == 0:
                creature_cards.append(self.create_creature())
            elif i % 2 == 1:
                artifact_cards.append(self.create_artifact())
            else:
                spell_cards.append(self.create_spell())

        return {
            "creature_cards": creature_cards,
            "artifact_cards": artifact_cards,
            "spell_cards": spell_cards

        }

    def get_supported_types(self) -> dict:
        return {
            "creatures": ["dragon", "goblin"],
            "spells": ["fireball"],
            "artifacts": ["mana_ring"]
        }
