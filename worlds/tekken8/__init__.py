from worlds.LauncherComponents import Component, Type, components
from worlds.LauncherComponents import launch as launch_component

from .world import Tekken8World as Tekken8World


def launch_client(*args):
    from .client import launch
    launch_component(launch, name="T8Client", args=args)

components.append(Component("Tekken 8 Client", "T8Client", func=launch_client,
                                component_type=Type.CLIENT,))
