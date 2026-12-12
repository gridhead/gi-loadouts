from pydantic import BaseModel

from ...type.arti import CCOL, FWOL, GBOE, PMOD, SDOE
from ...type.stat import ATTR, STAT


class team(BaseModel):
    __teamname__ = "Empyrean Sojourn"
    __pairdata__ = [ATTR(stat_name=STAT.energy_recharge_perc, stat_data=20)]
    __pairtext__ = "Energy Recharge +20%"
    __quaddata__ = []
    __quadtext__ = (
        "Increases the equipping character's Elemental Skill "
        "and Elemental Burst DMG by 25%. This may gain "
        "completely new blessings once the Xiao Lanterns "
        "rise high in the sky once more..."
    )


class fwol(team, FWOL):
    __name__ = "Blossom of the Ephemeral Dawn"


class pmod(team, PMOD):
    __name__ = "Plume of the Crystal Rill"


class sdoe(team, SDOE):
    __name__ = "Sundial of the Lingering Hours"


class gboe(team, GBOE):
    __name__ = "Goblet of Vernal Splendor"


class ccol(team, CCOL):
    __name__ = "Circlet of the Sunlit Firmament"
