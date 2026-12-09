from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class LobbyRegime:
    name: str
    weight: float
    bullet_dmg_share: float
    enemy_bullet_resist_adj: float
    enemy_spirit_resist_adj: float
    enemy_sp_mult: float
    focus_dps_mult: float


@dataclass(frozen=True)
class EncounterRegime:
    name: str
    is_duel: bool
    hunter_aura_coverage: float        # fraction of incoming bullet DPS originating within 15m aura
    juggernaut_uptime: float           # fraction of enemy bullet DPS slowed after first hit
    primary_target_threat_share: float # share of incoming threat from Billy's primary target
    allied_followup_mult: float        # allied team follow-up DPS multiplier on Billy's focus target (6v6 = 5 allies)
    aoe_shred_mult: float              # AoE aura shred leverage across clumped targets
    aoe_cleave_targets: float          # avg enemy heroes hit by Bashdown / Rising Ram / Heavy Melee cleave
    aoe_targets_9m: float              # avg enemy heroes within 9m aura (Torment Pulse / Scourge)
    ult_cast_prob: float               # probability Chain Gang is cast in this fight size
    ult_pull_targets: float            # baseline enemy heroes tethered by Chain Gang at base radius
    above_65_uptime: float             # realistic fraction of 12s fight spent >= 65% HP (Battle Vest / Enchanter's)
    kill_events_12s: float             # expected enemy kills Billy participates in (Healbane HealOnKill)
    antiheal_exposure: float           # fraction of lobby anti-heal active on Billy (lower in 1v1 than 6v6)
    focus_dps_mult: float              # relative focus-fire burst intensity
    ult_value_mult: float              # relative Chain Gang multi-target area/CD leverage
    focus_ehp_share: float             # weight split between FocusEHP and SustEHP


@dataclass(frozen=True)
class Checkpoint:
    name: str
    budget: int
    boons: int
    max_slots: int
    enemy_bullet_resist: float
    enemy_spirit_resist: float
    enemy_antiheal_mult: float
    enemy_bullet_dmg_share: float
    focus_fire_dps: float
    enemy_hp: float
    enemy_sp: float
    enemy_target_hps: float
    enemy_bullet_shred: float = 0.0
    enemy_spirit_shred: float = 0.0
    enemy_target_hps_p75: float = 0.0


@dataclass
class BuildMetrics:
    skirmish_dps: float
    burst_5s_dmg: float
    effective_hp_focus: float
    effective_hp_sustained: float
    engage_utility_score: float
    econ_tempo_score: float
    investment_bonus_value: float
    objective_score: float
    details: dict[str, Any] = field(default_factory=dict)


class HeroCombatModel(ABC):
    hero_id: int
    hero_name: str
    archetypes: list[str]

    @abstractmethod
    def evaluate_build(
        self,
        stats: dict[str, Any],
        item_names: set[str],
        cp: Checkpoint,
        archetype: str,
        total_souls: float | None = None,
        lobby_override: str | None = None,
        hps_override: float | None = None,
        ability_levels: tuple[int, int, int, int] | None = None,
    ) -> BuildMetrics:
        """Score an aggregate stat vector across the 6v6 Encounter x Lobby matrix."""