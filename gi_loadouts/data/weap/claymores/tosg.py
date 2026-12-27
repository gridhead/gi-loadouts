from ....type.rare import Rare
from ....type.weap import Claymore, WeaponStat, WeaponStatType
from ....type.weap.tier import Tier


class TorrentsOfSpring(Claymore):
    name: str = "Torrents of Spring"
    seco_stat: WeaponStat = WeaponStat(stat_name=WeaponStatType.attack_perc, stat_data=3.6)
    tier: Tier = Tier.Tier_4
    rare: Rare = Rare.Star_5
    refi_name: str = "Wavebreaking Thunder"
    refi_list: list[str] = [
        "The equipping character's ATK is increased by 16%. When their Electro attacks hit opponents, they gain \"Attendant's Measure\" for 15s: The Stellar-Conduct reaction DMG dealt by the active party member is increased by 20%. While this effect is active, hits from the equipping character's attacks that trigger Stellar-Conduct or are considered to deal Stellar-Conduct reaction DMG enhance the effect, granting the equipping character an additional 16% ATK and the active party member an additional 20% Stellar-Conduct reaction DMG bonus. These effects can be triggered even when the equipping character is off-field.",
        "The equipping character's ATK is increased by 20%. When their Electro attacks hit opponents, they gain \"Attendant's Measure\" for 15s: The Stellar-Conduct reaction DMG dealt by the active party member is increased by 25%. While this effect is active, hits from the equipping character's attacks that trigger Stellar-Conduct or are considered to deal Stellar-Conduct reaction DMG enhance the effect, granting the equipping character an additional 20% ATK and the active party member an additional 25% Stellar-Conduct reaction DMG bonus. These effects can be triggered even when the equipping character is off-field.",
        "The equipping character's ATK is increased by 24%. When their Electro attacks hit opponents, they gain \"Attendant's Measure\" for 15s: The Stellar-Conduct reaction DMG dealt by the active party member is increased by 30%. While this effect is active, hits from the equipping character's attacks that trigger Stellar-Conduct or are considered to deal Stellar-Conduct reaction DMG enhance the effect, granting the equipping character an additional 24% ATK and the active party member an additional 30% Stellar-Conduct reaction DMG bonus. These effects can be triggered even when the equipping character is off-field.",
        "The equipping character's ATK is increased by 28%. When their Electro attacks hit opponents, they gain \"Attendant's Measure\" for 15s: The Stellar-Conduct reaction DMG dealt by the active party member is increased by 35%. While this effect is active, hits from the equipping character's attacks that trigger Stellar-Conduct or are considered to deal Stellar-Conduct reaction DMG enhance the effect, granting the equipping character an additional 28% ATK and the active party member an additional 35% Stellar-Conduct reaction DMG bonus. These effects can be triggered even when the equipping character is off-field.",
        "The equipping character's ATK is increased by 32%. When their Electro attacks hit opponents, they gain \"Attendant's Measure\" for 15s: The Stellar-Conduct reaction DMG dealt by the active party member is increased by 40%. While this effect is active, hits from the equipping character's attacks that trigger Stellar-Conduct or are considered to deal Stellar-Conduct reaction DMG enhance the effect, granting the equipping character an additional 32% ATK and the active party member an additional 40% Stellar-Conduct reaction DMG bonus. These effects can be triggered even when the equipping character is off-field.",
    ]
    refi_stat: list[list[WeaponStat]] = [
        [WeaponStat(stat_name=WeaponStatType.attack_perc, stat_data=16.0)],
        [WeaponStat(stat_name=WeaponStatType.attack_perc, stat_data=20.0)],
        [WeaponStat(stat_name=WeaponStatType.attack_perc, stat_data=24.0)],
        [WeaponStat(stat_name=WeaponStatType.attack_perc, stat_data=28.0)],
        [WeaponStat(stat_name=WeaponStatType.attack_perc, stat_data=32.0)],
    ]
    file: str = "tosg"
