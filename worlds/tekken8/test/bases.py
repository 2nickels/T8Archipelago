from test.bases import WorldTestBase

from .. import Tekken8World


class Tekken8TestBase(WorldTestBase):  # pyright: ignore[reportGeneralTypeIssues]
    game = "Tekken 8"
    world: Tekken8World
