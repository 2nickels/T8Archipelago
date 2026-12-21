from _collections_abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import items, locations, regions, rules, web_world
from . import options as t8_options


class Tekken8World(World):
    """
    Tekken 8 is a fighting game, now you can play it like this
    """

    game = "Tekken 8"

    web = web_world.Tekken8WebWorld()

    options_dataclass = t8_options.Tekken8Options
    options: t8_options.Tekken8Options  # pyright: ignore[reportIncompatibleVariableOverride]

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Character Select"

    def create_regions(self) -> None:
        regions.create_all_regions(self)
        locations.create_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.Tekken8Item:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_filler_item()

    def fill_slot_data(self) -> Mapping[str, Any]:
        super().fill_slot_data()

        return {
            "starting_character": self.options.starting_character.current_key
        }
