from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from . import Tekken8World


ITEM_NAME_TO_ID = {
    "Paul": 1,
    "Law": 2,
    "King": 3,
    "Yoshimitsu": 4,
    "Hwoarang": 5,
    "Xiaoyu": 6,
    "Jin": 7,
    "Bryan": 8,
    "Kazuya": 9,
    "Steve": 10,
    "Jack": 11,
    "Asuka": 12,
    "Devil": 13,
    "Feng": 14,
    "Lili": 15,
    "Dragunov": 16,
    "Leo": 17,
    "Lars": 18,
    "Alisa": 19,
    "Claudio": 20,
    "Shaheen": 21,
    "Nina": 22,
    "Lee": 23,
    "Kuma": 24,
    "Panda": 25,
    "Zafina": 26,
    "Leroy": 27,
    "Jun": 28,
    "Reina": 29,
    "Azucena": 30,
    "Victor": 31,
    "Raven": 32,
    "Eddy": 33,
    "Lidia": 34,
    "Heihachi": 35,
    "Clive": 36,
    "Anna": 37,
    "Fahkumram": 38,
    "Armor": 39,
    "Miary": 40,
    "Kunimitsu": 41,
    "Bob": 42,
    "Roger": 43,
    "Tekken Trophy Piece 1": 44,
    "Tekken Trophy Piece 2": 45,
    "Tekken Trophy Piece 3": 46,
    "Tekken Trophy Piece 4": 47,
    "Tekken Trophy Piece 5": 48,
    "Tekken Trophy Piece 6": 49,
    "Tekken Trophy Piece 7": 50,
    "Tekken Trophy Piece 8": 51,
    "Bob Burgers Coupon": 52,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Paul": ItemClassification.progression,
    "Law": ItemClassification.progression,
    "King": ItemClassification.progression,
    "Yoshimitsu": ItemClassification.progression,
    "Hwoarang": ItemClassification.progression,
    "Xiaoyu": ItemClassification.progression,
    "Jin": ItemClassification.progression,
    "Bryan": ItemClassification.progression,
    "Kazuya": ItemClassification.progression,
    "Steve": ItemClassification.progression,
    "Jack": ItemClassification.progression,
    "Asuka": ItemClassification.progression,
    "Devil": ItemClassification.progression,
    "Feng": ItemClassification.progression,
    "Lili": ItemClassification.progression,
    "Dragunov": ItemClassification.progression,
    "Leo": ItemClassification.progression,
    "Lars": ItemClassification.progression,
    "Alisa": ItemClassification.progression,
    "Claudio": ItemClassification.progression,
    "Shaheen": ItemClassification.progression,
    "Nina": ItemClassification.progression,
    "Lee": ItemClassification.progression,
    "Kuma": ItemClassification.progression,
    "Panda": ItemClassification.progression,
    "Zafina": ItemClassification.progression,
    "Leroy": ItemClassification.progression,
    "Jun": ItemClassification.progression,
    "Reina": ItemClassification.progression,
    "Azucena": ItemClassification.progression,
    "Victor": ItemClassification.progression,
    "Raven": ItemClassification.progression,
    "Eddy": ItemClassification.progression,
    "Lidia": ItemClassification.progression,
    "Heihachi": ItemClassification.progression,
    "Clive": ItemClassification.progression,
    "Anna": ItemClassification.progression,
    "Fahkumram": ItemClassification.progression,
    "Armor": ItemClassification.progression,
    "Miary": ItemClassification.progression,
    "Kunimitsu": ItemClassification.progression,
    "Bob": ItemClassification.progression,
    "Roger": ItemClassification.progression,
    "Bob Burgers Coupon": ItemClassification.filler,
    "Tekken Trophy Piece 1": ItemClassification.progression,
    "Tekken Trophy Piece 2": ItemClassification.progression,
    "Tekken Trophy Piece 3": ItemClassification.progression,
    "Tekken Trophy Piece 4": ItemClassification.progression,
    "Tekken Trophy Piece 5": ItemClassification.progression,
    "Tekken Trophy Piece 6": ItemClassification.progression,
    "Tekken Trophy Piece 7": ItemClassification.progression,
    "Tekken Trophy Piece 8": ItemClassification.progression,
}

class Tekken8Item(Item):
    game = "Tekken 8"

def get_filler_item() -> str:
    return "Bob Burgers Coupon"

def create_item_with_correct_classification(world: Tekken8World, name: str) -> Tekken8Item:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name.title()]

    return Tekken8Item(name, classification, ITEM_NAME_TO_ID[name.title()], world.player)

def create_all_items(world: Tekken8World) -> None:
    starting_char = world.options.starting_character.current_key.capitalize()
    print(f"Starting Character: {starting_char}")
    if starting_char == "random":
        world.options.starting_character.value = world.random.randint(1, 43)
        world.multiworld.push_precollected(world.create_item(world.options.starting_character.current_key))
    world.multiworld.push_precollected(world.create_item(starting_char))

    itempool: list[Item] = [
        world.create_item(name) for name in ITEM_NAME_TO_ID.keys()
        if name != starting_char and name != "Bob Burgers Coupon"
    ]

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool
