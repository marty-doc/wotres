# comp7_core.gui.battle_results.components.comp7_core_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_core.gui.battle_results.components.comp7_core_components
- **Objects:** 153
- **Updated:** 2026-12-02 10:58:32

## Objects

### comp7_core.gui.battle_results.components.comp7_core_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AllComp7CoreVehicleStatValuesBlock", 
    "Comp7CoreTeamStatsBlock", 
    "Comp7CoreVehicleStatValuesBlock", 
    "Comp7CoreVehicleStatsBlock", 
    "EfficiencyTitleWithSkills", 
    "EntityCaptured", 
    "IsDeserterFlag", 
    "PersonalVehiclesComp7CoreStatsBlock", 
    "R", 
    "RegularVehicleStatValuesBlock", 
    "RegularVehicleStatsBlock", 
    "TeamStatsBlock", 
    "_getStunFilter", 
    "absolute_import", 
    "backport", 
    "base", 
    "checkIfDeserter", 
    "style"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreTeamStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.vehicles.TeamStatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "capturePoints", 
    "capturedPointsOfInterest", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damageDealtBySkills", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "healed", 
    "hits", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "roleSkillUsed", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturedPointsOfInterest

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Armor and Protection, Damage and Destruction, Entities and Components

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealtBySkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Crew and Skills, Damage and Destruction, Entities and Components

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damagedKilled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.healed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.hits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Penetration and Ricochets

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.roleSkillUsed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Aiming and Accuracy, Damage and Destruction, Entities and Components

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Detection and Visibility, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.teamHitsDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isSuperSquad", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "prestigePoints", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievementsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.badge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.fortResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.hasSelectedBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonalSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPrematureLeave

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isSuperSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.prestigePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rankIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.realKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.squadIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.statValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeStripIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleShortName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleSort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStatePrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStateSuffix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xpSort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.EntityCaptured

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "POI_CAPTURABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_RegularVehicleStatValuesBlock__rawDamageAssistedStun", 
    "_RegularVehicleStatValuesBlock__rawStunNum", 
    "_filters", 
    "_isPersonal", 
    "addFilters", 
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getVO", 
    "hits", 
    "lobbyContext", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "setPersonal", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.addFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.capturePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Armor and Protection, Damage and Destruction, Entities and Components

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damagedKilled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.directHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.hits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.mileage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.noDamageDirectHitsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.piercingsReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Penetration and Ricochets

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.sniperDamageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Aiming and Accuracy, Damage and Destruction, Entities and Components

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Detection and Visibility, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.teamHitsDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "_isObserver", 
    "_processVehicles", 
    "_setAchievements", 
    "_setBadge", 
    "_setPlayerInfo", 
    "_setTotalStats", 
    "_setVehicleInfo", 
    "_setVehicleState", 
    "_setVehiclesStats", 
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._processVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, noPenalties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievementsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.badge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.fortResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.hasSelectedBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isKilledByTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonalSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPrematureLeave

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.killerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rankIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.realKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.respawns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.squadIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.statValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeStripIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleShortName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleSort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStatePrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStateSuffix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xpSort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TeamStatsBlock__class", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components._getStunFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.comp7_core_components.checkIfDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, fairplayViolation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **INHERITS** -> gui.battle_results.components.vehicles.RegularVehicleStatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievements (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.squadIndex (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerRank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.killerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleState (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isSuperSquad (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.statValues (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.realKills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xp (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.fortResource (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rankIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.kills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.intCD (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.prestigePoints (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.deathReason (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xpSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicles (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.player (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonal (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.tkills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.respawns (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.badge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag._convert (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.EntityCaptured - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.spotted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.mileage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.getVO (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.shots (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setPersonal (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.hits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.addFilters (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills._convert (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- comp7_core.gui.battle_results.components.comp7_core_components - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreTeamStatsBlock - **INHERITS** -> gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setAchievements (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.killerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleState (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleState (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._processVehicles (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.statValues (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xp (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setTotalStats (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.intCD (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.deathReason (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rankIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.player (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonal (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.badge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievements (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.kills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.fortResource (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.realKills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setPlayerInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehiclesStats (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setBadge (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.tkills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerRank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicles (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.squadIndex (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.respawns (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xpSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **INHERITS** -> gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.spotted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.mileage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.healed (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.roleSkillUsed (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealtBySkills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.hits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturedPointsOfInterest (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.shots (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunNum (Runtime property descriptor)