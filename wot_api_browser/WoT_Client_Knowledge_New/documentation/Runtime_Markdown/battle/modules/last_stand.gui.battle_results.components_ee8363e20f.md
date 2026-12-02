# last_stand.gui.battle_results.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_results.components
- **Objects:** 57
- **Updated:** 2026-12-02 11:20:30

## Objects

### last_stand.gui.battle_results.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_results/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "DEATH_REASON_ALIVE", 
    "INVALID_BATTLE_PLACE", 
    "LSAfkSortKey", 
    "LSBattleFinishResultBlock", 
    "LSBattlesTeamStatsBlock", 
    "LSCompletedDifficultyMissions", 
    "LSEffectivenessPointsItem", 
    "LSGeometryIdItem", 
    "LSObeliskPointsItem", 
    "LSPhaseItem", 
    "LSPhasesCountItem", 
    "LSPrevBestMissionsCountItem", 
    "LSTimeItem", 
    "LSVehicleStatsBlock", 
    "PersonalFirstTeamItemSortKey", 
    "absolute_import", 
    "base", 
    "cmp", 
    "common", 
    "parseTypeID", 
    "sort_keys"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.INVALID_BATTLE_PLACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSAfkSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp", 
    "_isAfk"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys.TeamItemSortKey"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSAfkSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSAfkSortKey"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSAfkSortKey._isAfk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSAfkSortKey"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.common.RegularFinishResultBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonClarificationLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.fullResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.shortResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSCompletedDifficultyMissions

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.battle_results.components.LSCompletedDifficultyMissions._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSCompletedDifficultyMissions"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.battle_results.components.LSEffectivenessPointsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSEffectivenessPointsItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSEffectivenessPointsItem"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSGeometryIdItem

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

### last_stand.gui.battle_results.components.LSGeometryIdItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSGeometryIdItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSObeliskPointsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSObeliskPointsItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSObeliskPointsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSPhaseItem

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

### last_stand.gui.battle_results.components.LSPhaseItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSPhaseItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSPhasesCountItem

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

### last_stand.gui.battle_results.components.LSPhasesCountItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSPhasesCountItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.battle_results.components.LSTimeItem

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

### last_stand.gui.battle_results.components.LSTimeItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSTimeItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSVehicleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "badgeID", 
    "badgeSuffixID", 
    "clanAbbrev", 
    "damageDealt", 
    "deathReason", 
    "hasPenalties", 
    "isOwnSquad", 
    "isPlayer", 
    "killerName", 
    "kills", 
    "playerDBID", 
    "playerName", 
    "progressPoints", 
    "respawnsCount", 
    "setRecord", 
    "squadID", 
    "vehicleCD", 
    "vehicleIsIGR", 
    "vehicleLvl", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleType"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeSuffixID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Clans and Team Play, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.hasPenalties

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.isOwnSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.killerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.progressPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.respawnsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.squadID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleIsIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleShortName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "_sortKey"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys.TeamItemSortKey"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.battle_results.components.parseTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- last_stand.gui.battle_results.components.LSBattleFinishResultBlock - **INHERITS** -> gui.battle_results.components.common.RegularFinishResultBlock (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSBattleFinishResultBlock.shortResultLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSBattleFinishResultBlock.fullResultLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSBattleFinishResultBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey - **INHERITS** -> gui.battle_results.reusable.sort_keys.TeamItemSortKey (Runtime class __bases__)
- last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey._cmp (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSCompletedDifficultyMissions - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSCompletedDifficultyMissions - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSCompletedDifficultyMissions._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSPhasesCountItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSPhasesCountItem - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSPhasesCountItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleLvl (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.squadID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.killerName (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerDBID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.isOwnSquad (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.isPlayer (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleIsIGR (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeSuffixID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.respawnsCount (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleType (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.progressPoints (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerName (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.deathReason (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.damageDealt (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.clanAbbrev (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleCD (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.hasPenalties (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.kills (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleName (Runtime property descriptor)
- last_stand.gui.battle_results.components - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- last_stand.gui.battle_results.components.LSAfkSortKey - **INHERITS** -> gui.battle_results.reusable.sort_keys.TeamItemSortKey (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSAfkSortKey - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSAfkSortKey._cmp (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSAfkSortKey - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSAfkSortKey._isAfk (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSGeometryIdItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSGeometryIdItem - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSGeometryIdItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components - **IMPORTS** -> gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- last_stand.gui.battle_results.components.LSPhaseItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSPhaseItem - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSPhaseItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSObeliskPointsItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSObeliskPointsItem - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSObeliskPointsItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSTimeItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSTimeItem - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSTimeItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components - **IMPORTS** -> gui.battle_results.components.common (Runtime module namespace reference)
- last_stand.gui.battle_results.components.LSEffectivenessPointsItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSEffectivenessPointsItem - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSEffectivenessPointsItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem - **DECLARES_METHOD** -> last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem._convert (Runtime class dictionary)