from worlds.LauncherComponents import Component, Type, components


def run_client(*launc_args: str):
    from .client import launch
    launch()

components.append(
    Component(
        "Tekken 8 Client",
        func = run_client,
        game_name = "Tekken 8",
        component_type = Type.CLIENT,
    )
)
