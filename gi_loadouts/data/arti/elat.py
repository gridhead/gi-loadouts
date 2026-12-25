from pydantic import BaseModel

from ...type.arti import CCOL, FWOL, GBOE, PMOD, SDOE
from ...type.stat import ATTR, STAT


class team(BaseModel):
    __teamname__ = "Epochal Advent"
    __pairdata__ = [ATTR(stat_name=STAT.attack_perc, stat_data=18)]
    __pairtext__ = "ATK +18%"
    __quaddata__ = []
    __quadtext__ = "The equipping character gains 1 Starspark when they use an Elemental Skill, Elemental Burst, or perform a Normal Attack. Up to 2 Starsparks can be held at once. The equipping character gains Undying Radiance while holding at least 1 Starspark. This effect increases the CRIT Rate of their Cryo DMG by 20%, with an additional 20% CRIT Rate if that DMG is Stellar Glimmer reaction DMG. The equipping character loses 1 Starspark every 3s while on the field. Undying Radiance ends when all Starsparks are extinguished."


class fwol(team, FWOL):
    __name__ = "Blossom of Grace"


class pmod(team, PMOD):
    __name__ = "Pinion of Ordained Duty"


class sdoe(team, SDOE):
    __name__ = "Sundial of the Everfaithful"


class gboe(team, GBOE):
    __name__ = "Chalice of Steadfastness"


class ccol(team, CCOL):
    __name__ = "Crown of Righteousness"
