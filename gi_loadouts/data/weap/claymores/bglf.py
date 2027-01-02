from ....type.rare import Rare
from ....type.weap import Claymore, WeaponStat, WeaponStatType
from ....type.weap.tier import Tier


class BlazingLionfang(Claymore):
    name: str = "Blazing Lionfang"
    seco_stat: WeaponStat = WeaponStat(
        stat_name=WeaponStatType.energy_recharge_perc, stat_data=10.0
    )
    tier: Tier = Tier.Tier_2
    rare: Rare = Rare.Star_4
    refi_name: str = "Song of Our Covenant"
    refi_list: list[str] = [
        "After the equipping character has been off-field for at least 5s, they gain the Revitalizing Spark effect: ATK is increased by 20%. Switching them on-field while in combat will deal AoE DMG to nearby opponents equal to 280% of the equipping character's ATK, and this can be triggered once every 14s. The Revitalizing Spark effect will be canceled after the character has been on-field for more than 10s.",
        "After the equipping character has been off-field for at least 5s, they gain the Revitalizing Spark effect: ATK is increased by 25%. Switching them on-field while in combat will deal AoE DMG to nearby opponents equal to 350% of the equipping character's ATK, and this can be triggered once every 14s. The Revitalizing Spark effect will be canceled after the character has been on-field for more than 10s.",
        "After the equipping character has been off-field for at least 5s, they gain the Revitalizing Spark effect: ATK is increased by 30%. Switching them on-field while in combat will deal AoE DMG to nearby opponents equal to 420% of the equipping character's ATK, and this can be triggered once every 14s. The Revitalizing Spark effect will be canceled after the character has been on-field for more than 10s.",
        "After the equipping character has been off-field for at least 5s, they gain the Revitalizing Spark effect: ATK is increased by 35%. Switching them on-field while in combat will deal AoE DMG to nearby opponents equal to 490% of the equipping character's ATK, and this can be triggered once every 14s. The Revitalizing Spark effect will be canceled after the character has been on-field for more than 10s.",
        "After the equipping character has been off-field for at least 5s, they gain the Revitalizing Spark effect: ATK is increased by 40%. Switching them on-field while in combat will deal AoE DMG to nearby opponents equal to 560% of the equipping character's ATK, and this can be triggered once every 14s. The Revitalizing Spark effect will be canceled after the character has been on-field for more than 10s.",
    ]
    file: str = "bglf"
