from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from . import Tekken8World

def create_all_regions(world: Tekken8World) -> None:
    character_select = Region("Character Select", world.player, world.multiworld)

    regions = [character_select]

    world.multiworld.regions += regions
