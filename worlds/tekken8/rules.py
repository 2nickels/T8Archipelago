from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has, HasAll

from .items import ITEM_NAME_TO_ID
from .locations import LOCATION_NAME_TO_ID

if TYPE_CHECKING:
    from . import Tekken8World

def set_all_rules(world: Tekken8World) -> None:
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_location_rules(world: Tekken8World):
    for char, id in ITEM_NAME_TO_ID.items():
        if char != "Bob Burgers Coupon" and "Tekken Trophy Piece" not in char:
            keys = list(LOCATION_NAME_TO_ID.keys())
            ids = list(LOCATION_NAME_TO_ID.values()).index(id*2)

            character_unlocked = Has(char)
            win_with_char = world.get_location(keys[ids-1])
            five_wins = world.get_location(keys[ids])

            world.set_rule(win_with_char, character_unlocked)
            world.set_rule(five_wins, character_unlocked)

def set_completion_condition(world: Tekken8World):
    world.set_completion_rule(HasAll(
        "Tekken Trophy Piece 1",
        "Tekken Trophy Piece 2",
        "Tekken Trophy Piece 3",
        "Tekken Trophy Piece 4",
        "Tekken Trophy Piece 5",
        "Tekken Trophy Piece 6",
        "Tekken Trophy Piece 7",
        "Tekken Trophy Piece 8")
    )
