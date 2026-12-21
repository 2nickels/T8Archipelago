import unittest  # noqa: F401

from CommonClient import CommonContext

from .. import Tekken8World, client  # noqa: F401
from .. import options as t8_options
from .bases import Tekken8TestBase

options_dataclass = t8_options.Tekken8Options
options: t8_options.Tekken8Options
ctx = CommonContext


class Test(Tekken8TestBase):
    options = {  # noqa: RUF012
        "starting_character": "random"
    }
