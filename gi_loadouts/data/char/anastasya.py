from ...type.char import BaseStat, Char
from ...type.rare import Rare
from ...type.stat import STAT
from ...type.vson import Vision
from ...type.weap import WeaponType


class Anastasya(Char):
    __statdata__: dict = {0: 0.0, 1: 0.0, 2: 9.6, 3: 19.2, 4: 19.2, 5: 28.8, 6: 38.4}
    __statname__: STAT = STAT.critical_damage_perc
    name: str = "Anastasya"
    rare: Rare = Rare.Star_5
    base: BaseStat = BaseStat(attack=27.7438, defense=60.60779, health_points=991.4528)
    ascn: BaseStat = BaseStat(attack=113.922714, defense=248.8941, health_points=4071.4412)
    weapon: WeaponType = WeaponType.bow
    vision: Vision = Vision.cryo
    cons_name: str = "Autocratrix Anastasis"
    afln: str = "Court of the Pale Star"
    head: str = "Frostcrown Revival"
