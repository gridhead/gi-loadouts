from ...type.char import BaseStat, Char
from ...type.rare import Rare
from ...type.stat import STAT
from ...type.vson import Vision
from ...type.weap import WeaponType


class Danica(Char):
    __statdata__: dict = {0: 0.0, 1: 0.0, 2: 7.2, 3: 14.4, 4: 14.4, 5: 21.6, 6: 28.8}
    __statname__: STAT = STAT.attack_perc
    name: str = "Danica"
    rare: Rare = Rare.Star_5
    base: BaseStat = BaseStat(attack=26.2542, defense=60.4283, health_points=1015.2858)
    ascn: BaseStat = BaseStat(attack=107.80606, defense=248.157, health_points=4169.3125)
    weapon: WeaponType = WeaponType.claymore
    vision: Vision = Vision.electro
    cons_name: str = "Orcinus Orca"
    afln: str = "Zapolyarny Palace"
    head: str = "Winter Palace's Attendant Shadow"
