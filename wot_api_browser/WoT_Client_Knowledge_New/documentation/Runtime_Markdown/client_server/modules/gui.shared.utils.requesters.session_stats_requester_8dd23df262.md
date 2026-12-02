# gui.shared.utils.requesters.session_stats_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.session_stats_requester
- **Objects:** 115
- **Updated:** 2026-12-02 11:17:32

## Objects

### gui.shared.utils.requesters.session_stats_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/session_stats_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AbstractSyncDataRequester", 
    "BaseAccountStats", 
    "BaseStats", 
    "BaseVehicleStats", 
    "BigWorld", 
    "CreditsDetails", 
    "CrystalDetails", 
    "IRandomAccountStats", 
    "IRandomVehStats", 
    "ISessionStatsRequester", 
    "ISettingsCore", 
    "RandomAccountStats", 
    "RandomVehStats", 
    "RatioValue", 
    "SessionStatsRequester", 
    "ValueWithDelta", 
    "_ARENA_TYPE_TO_RETURN_CLASS_MAP", 
    "_StatKind", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_sumRecords", 
    "averageVehicleLevel", 
    "creditsDetails", 
    "crystalDetails"
  ], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats._sumRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data, *startWithStrings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.averageVehicleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.creditsDetails

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.crystalDetails

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "averageDamage", 
    "averageFrags", 
    "averageXp", 
    "battleCnt", 
    "blockedDamage", 
    "freeXP", 
    "helpDamage", 
    "incomeCredits", 
    "incomeCrystal", 
    "netCredits", 
    "netCrystal", 
    "ratioDamage", 
    "ratioKill", 
    "spotted", 
    "survivedRatio", 
    "winRate", 
    "wins", 
    "xp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.averageDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.averageFrags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.averageXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.battleCnt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.blockedDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.helpDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCrystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.netCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.BaseStats.netCrystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioKill

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.survivedRatio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.winRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.wins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseStats.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CreditsDetails(base, battlePayments, noPenalty, boosters, event, friendlyFireCompensation, squadBonus, aogasFactor, friendlyFirePenalty, autoRepair, autoLoad, autoEquip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aogasFactor", 
    "autoEquip", 
    "autoLoad", 
    "autoRepair", 
    "base", 
    "battlePayments", 
    "boosters", 
    "event", 
    "friendlyFireCompensation", 
    "friendlyFirePenalty", 
    "noPenalty", 
    "squadBonus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CreditsDetails object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CreditsDetails object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.aogasFactor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.base

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.battlePayments

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.boosters

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.event

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFireCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFirePenalty

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.noPenalty

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.squadBonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CrystalDetails(base, achievement, event, autoEquip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "achievement", 
    "autoEquip", 
    "base", 
    "event"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CrystalDetails object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CrystalDetails object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.achievement

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.autoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.base

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.event

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IBaseAccountStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats.wtr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.IRandomVehStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IBaseVehStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.IRandomVehStats.wtr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.IRandomVehStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getAccountStats", 
    "getAccountWtr", 
    "getStatsVehList", 
    "getVehiclesStats"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountWtr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getStatsVehList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.session_stats_requester.RandomAccountStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats", 
    "skeletons.gui.shared.utils.requesters.IRandomAccountStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RandomAccountStats.wtr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RandomAccountStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RandomVehStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats", 
    "skeletons.gui.shared.utils.requesters.IRandomVehStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RandomVehStats.wtr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RandomVehStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RatioValue

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RatioValue(ratio, dealt, received)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dealt", 
    "ratio", 
    "received"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RatioValue._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RatioValue._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RatioValue object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RatioValue._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RatioValue object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RatioValue.dealt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RatioValue.ratio

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.RatioValue.received

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SessionStatsRequester__getStats", 
    "_SessionStatsRequester__getWtr", 
    "_requestCache", 
    "getAccountStats", 
    "getAccountWtr", 
    "getStatsVehList", 
    "getVehiclesStats", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ISessionStatsRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getWtr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountWtr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getStatsVehList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValueWithDelta(value, delta)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "delta", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValueWithDelta object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValueWithDelta object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.delta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester._StatKind

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DAY_STAT", 
    "VEHICLE_DAY_STAT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.session_stats_requester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.ISessionStatsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getStatsVehList (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getVehiclesStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getWtr (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountWtr (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBaseAccountStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.aogasFactor (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.squadBonus (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.noPenalty (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoEquip (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.base (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.event (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFireCompensation (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFirePenalty (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoLoad (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoRepair (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.boosters (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CreditsDetails.battlePayments (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.IRandomVehStats - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBaseVehStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.IRandomVehStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.IRandomVehStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getStatsVehList (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getVehiclesStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountWtr (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester._StatKind - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats - **INHERITS** -> gui.shared.utils.requesters.session_stats_requester.BaseStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomAccountStats - **INHERITS** -> gui.shared.utils.requesters.session_stats_requester.BaseAccountStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomAccountStats - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRandomAccountStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomAccountStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.RandomAccountStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.value (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.delta (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RandomVehStats - **INHERITS** -> gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomVehStats - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRandomVehStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomVehStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.RandomVehStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RatioValue - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RatioValue - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.RatioValue.received (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RatioValue - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.RatioValue.ratio (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RatioValue - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.RatioValue._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.RatioValue - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.RatioValue._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.RatioValue - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.RatioValue._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.RatioValue - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.RatioValue.dealt (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.spotted (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.battleCnt (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.winRate (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.averageXp (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.xp (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.netCredits (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.netCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCredits (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.wins (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.averageFrags (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.blockedDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioKill (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.averageDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.helpDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseStats.survivedRatio (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.CrystalDetails._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.CrystalDetails._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CrystalDetails.autoEquip (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CrystalDetails.base (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.CrystalDetails._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CrystalDetails.event (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.CrystalDetails.achievement (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.init (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.options (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats - **INHERITS** -> gui.shared.utils.requesters.session_stats_requester.BaseStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.averageVehicleLevel (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.creditsDetails (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.session_stats_requester.BaseAccountStats._sumRecords (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.crystalDetails (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)