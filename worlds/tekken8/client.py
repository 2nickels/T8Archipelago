from __future__ import annotations

import asyncio
import logging
from argparse import Namespace  # noqa
from dataclasses import dataclass
from enum import Enum
from json import loads
from pathlib import Path  # noqa
from typing import Any

import requests

from CommonClient import ClientCommandProcessor, CommonContext, NetworkItem, get_base_parser, gui_enabled, server_loop
from Utils import async_start, init_logging  # noqa

from . import items, locations, options, rules, wins_per  # noqa

logger = logging.getLogger("Client")

cid_to_iid = {
    0: 1,    # PAUL
    1: 2,    # LAW
    2: 3,    # KING
    3: 4,    # YOSHIMITSU
    4: 5,    # HWOARANG
    5: 6,    # XIAOYU
    6: 7,    # JIN
    7: 8,    # BRYAN
    8: 9,    # KAZUYA
    9: 10,   # STEVE
    10: 11,  # JACK
    11: 12,  # ASUKA
    12: 13,  # DEVIL
    13: 14,  # FENG
    14: 15,  # LILI
    15: 16,  # DRAGUNOV
    16: 17,  # LEO
    17: 18,  # LARS
    18: 19,  # ALISA
    19: 20,  # CLAUDIO
    20: 21,  # SHAHEEN
    21: 22,  # NINA
    22: 23,  # LEE
    23: 24,  # KUMA
    24: 25,  # PANDA
    28: 26,  # ZAFINA
    29: 27,  # LEROY
    32: 28,  # JUN
    33: 29,  # REINA
    34: 30,  # AZUCENA
    35: 31,  # VICTOR
    36: 32,  # RAVEN
    38: 33,  # EDDY
    39: 34,  # LIDIA
    40: 35,  # HEIHACHI
    41: 36,  # CLIVE
    42: 37,  # ANNA
    43: 38,  # FAHKUMRAM
    44: 39,  # ARMOR
    45: 40,  # MIARY
    46: 41,  # KUNIMITSU
    47: 42,  # BOB
    48: 43   # ROGER
}

@dataclass
class Replay:
    battle_at: int
    battle_type: int
    game_version: int
    p1_area_id: int
    p1_chara_id: int
    p1_lang: str
    p1_name: str
    p1_polaris_id: str
    p1_power: int
    p1_rank: int
    p1_rating_before: int
    p1_rating_change: int
    p1_region_id: int
    p1_rounds: int
    p1_user_id: int
    p2_area_id: int
    p2_chara_id: int
    p2_lang: str
    p2_name: str
    p2_polaris_id: str
    p2_power: int
    p2_rank: int
    p2_rating_before: int
    p2_rating_change: int
    p2_region_id: int
    p2_rounds: int
    p2_user_id: int
    stage_id: int
    winner: int

class ConnectionStatus(Enum):
    NOT_CONNECTED = 0
    CONNECTED = 1

class T8CommandProcessor(ClientCommandProcessor):
    ctx: T8Context

    '''def _cmd_characters(self):
        """List characters currently available to you."""
        self.ctx.cmd_characters()'''

    def _cmd_set_player_id(self, t8id: str = ""):
        """Set your Polaris/Tekken 8 ID. Usage: /set_player_id 1a24bcDe5FG6"""
        if not t8id:
            self.output("Please input a Tekken ID. Usage: /set_player_id 1a24bcDe5FG6")
            return
        self.ctx.cmd_set_player_id([t8id] if t8id else [])

    def _cmd_id(self, t8id: str = ""):
        """Alias for /set_player_id."""
        self._cmd_set_player_id(t8id)

    def _cmd_check_for_win(self):
        """Scan Wavu API for new wins."""
        self.ctx.cmd_check_for_win()

class T8Context(CommonContext):
    game = "Tekken 8"
    items_handling = 0b111
    client_loop = asyncio.Task[None]

    connection_status: ConnectionStatus = ConnectionStatus.NOT_CONNECTED

    def __init__(
        self, server_address: str | None = None, password: str | None = None) -> None:
        super().__init__(server_address, password)

        self.slot_data = {}
        self.pending_locations = set()
        self.obtained_characters: list[Any] = []
        self.t8id = ""
        self.command_processor = T8CommandProcessor
        self.sent_locs = []
        self.wins_per_character: dict[str, int] = wins_per.wins_per_character
        self.win_tracker = ""
        self.starting_character = options.StartingCharacter.current_key

    def output(self, text: str) -> None:
        # This shows in the GUI log pane (because of logging_pairs = [("Client","Archipelago")])
            try:
                logger.info(text)
            except Exception:
                # ultra-safe fallback
                print(text)  # noqa: T201

#     def run_gui(self):
#         from kvui import GameManager
#
#         class T8Manager(GameManager):
#             logging_pairs = [  # noqa: RUF012
#                 ("Client", "Archipelago")
#             ]
#             base_title = "Archipelago Tekken 8 Client"
#
#         self.ui = T8Manager(self)
#         self.ui_task = asyncio.create_task(self.ui.async_run(), name="UI")  # pyright: ignore[reportOptionalMemberAccess]

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            await super().server_auth(password_requested)

        await self.get_username()
        await self.send_connect()

    async def disconnect(self, allow_autoreconnect: bool = False):
        await super().disconnect(allow_autoreconnect)

    def is_connected(self) -> bool:
        return self.server and self.server.socket.open  # pyright: ignore[reportReturnType]

    def handle_connection_loss(self, msg: str) -> None:
        super().handle_connection_loss(msg)

    def on_package(self, cmd: str, args: dict):
        super().on_package(cmd, args)

        if cmd == "Connected":
            self.win_tracker = f"Tekken8_team{self.team}_slot{self.slot}_wins"
            self.t8id = f"Tekken8_team{self.team}_slot{self.slot}_id"
            self.set_notify(self.win_tracker, self.t8id)
            self.output("IMPORTANT: Please use /id to enter your Tekken ID")
            slot_data = args.get("slot_data", {})
            starting_character = slot_data.get("starting_character")
            self.output(f"Starting character: {starting_character.title()}")

        elif cmd in ("Retrieved", "SetReply"):
            if self.win_tracker in args.get("keys", {}) or args.get("key") == self.win_tracker:
                if self.stored_data.get(self.win_tracker) is None:
                    self.stored_data[self.win_tracker] = {}
                #print(f"Wins: {self.stored_data[self.win_tracker]}")

            if self.t8id in args.get("keys", {}) or args.get("key") == self.t8id:
                if self.stored_data.get(self.t8id) is None:
                    self.stored_data[self.t8id] = ""
                #print(f"ID: {self.stored_data[self.t8id]}")

        elif cmd == "ReceivedItems":
            if args["index"] == 0:
                self.obtained_characters.clear()

            for item in args["items"]:
                self.obtained_characters.append(NetworkItem(*item).item)
            # print(self.obtained_characters)
            # print(self.slot_info)
            # print(self.starting_character)

    async def win_count_update(self, char: str):
        wins = self.stored_data.get(self.win_tracker)
        if not wins:
            wins = {}

        temp = wins.get(char, 0) + 1
        wins[char] = temp
        self.stored_data[self.win_tracker] = wins

        await self.send_msgs([{
            "cmd": "Set",
            "key": self.win_tracker,
            "default": {},
            "want_reply": True,
            "operations": [
                {
                    "operation": "update",
                    "value": {char: temp}
                }
            ]
        }])


    def win_scanner(self, cid: int):
        sent_locs = self.checked_locations

        item_id = 0
        try:
            item_id = cid_to_iid[cid]
        except KeyError as _:
            self.output("ERROR: invalid character ID")
            return

        ilist = items.ITEM_NAME_TO_ID
        loc = item_id * 2
        char_name = list(ilist.keys())[list(ilist.values()).index(item_id)]
        wins = self.stored_data.get(self.win_tracker)
        wpc = wins.get(char_name, 0)  # pyright: ignore[reportOptionalMemberAccess]
        if item_id in self.obtained_characters:
            if loc-1 not in sent_locs:
                async_start(self.check_locations([loc-1]))
                sent_locs.add(loc-1)
                #print(wpc)
            wpc += 1
            async_start(self.win_count_update(char_name))
            if wpc >= 5:
                async_start(self.check_locations([loc]))
                sent_locs.add(loc)
        else:
            self.output("Notice: Character not obtained")

    def cmd_check_for_win(self):
        response = requests.get("https://wank.wavu.wiki/api/replays")
        response.raise_for_status()
        #p = Path("worlds/tekken8/test/matches.json")
        replays = loads(response.text)
        t8id = self.stored_data.get(self.t8id) or ""

        if t8id == "":
            self.output("ERROR: No Tekken ID found.")
            return
        for games in replays:
            game = Replay(**games)
            match game.winner:
                case 1:
                    if game.p1_polaris_id == t8id:
                        self.win_scanner(game.p1_chara_id)
                        return
                case 2:
                    if game.p2_polaris_id == t8id:
                        self.win_scanner(game.p2_chara_id)
                        return

    def cmd_set_player_id(self, args: list[str]):
        if not args or len(args[0]) != 12:
            self.output("Error: Invalid Tekken ID")
            return

        tekken_id = args[0]
        self.stored_data[self.t8id] = tekken_id
        async_start(self.send_msgs([{
            "cmd": "Set",
            "key": self.t8id,
            "default": "",
            "want_reply": True,
            "operations": [
                {
                    "operation": "replace",
                    "value": tekken_id
                }
            ]
        }]))
        self.output(f"Success: Set ID to {tekken_id}.")

def launch(*launch_args: str):
    async def main():
        parser = get_base_parser()
        args = parser.parse_args(launch_args)

        ctx = T8Context(args.connect, args.password)

        ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
        if gui_enabled:
            ctx.run_gui()
        ctx.run_cli()

        while not ctx.exit_event.is_set():
            ctx.cmd_check_for_win()
            try:
                await asyncio.wait_for(ctx.exit_event.wait(), timeout=60.0)
            except TimeoutError:
                pass

        await ctx.exit_event.wait()

    #init_logging("T8Client")

    import colorama  # pyright: ignore[reportMissingModuleSource]
    colorama.just_fix_windows_console()
    asyncio.run(main())
    colorama.deinit()
