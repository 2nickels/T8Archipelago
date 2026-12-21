from dataclasses import dataclass

from Options import Choice, PerGameCommonOptions


class StartingCharacter(Choice):
    """
    The character you start the randomizer with
    """

    display_name = "Starting Character"

    option_paul = 0
    option_law = 1
    option_king = 2
    option_yoshimitsu = 3
    option_hwoarang = 4
    option_xiaoyu = 5
    option_jin = 6
    option_bryan = 7
    option_kazuya = 8
    option_steve = 9
    option_jack = 10
    option_asuka = 11
    option_devil = 12
    option_feng = 13
    option_lili = 14
    option_dragunov = 15
    option_leo = 16
    option_lars = 17
    option_alisa = 18
    option_claudio = 19
    option_shaheen = 20
    option_nina = 21
    option_lee = 22
    option_kuma = 23
    option_panda = 24
    option_zafina = 25
    option_leroy = 26
    option_jun = 27
    option_reina = 28
    option_azucena = 29
    option_victor = 30
    option_raven = 31
    option_eddy = 32
    option_lidia = 33
    option_heihachi = 34
    option_clive = 35
    option_anna = 36
    option_fahkumram = 37
    option_armor = 38
    option_miary = 39
    option_kunimitsu = 40
    option_bob = 41
    option_roger = 42

    default = "random"

@dataclass
class Tekken8Options(PerGameCommonOptions):
    starting_character: StartingCharacter
