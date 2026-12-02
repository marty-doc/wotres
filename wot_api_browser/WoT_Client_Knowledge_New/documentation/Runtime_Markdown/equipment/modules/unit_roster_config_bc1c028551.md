# unit_roster_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/unit_roster_config
- **Objects:** 67
- **Updated:** 2026-12-02 11:23:17

## Objects

### unit_roster_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/unit_roster_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BaseUnitRoster", 
    "BaseUnitRosterLimits", 
    "BaseUnitRosterSlot", 
    "BattleRoyaleRoster", 
    "Comp7LightRoster", 
    "Comp7LightSlot", 
    "Comp7Roster", 
    "Comp7Slot", 
    "EpicRoster", 
    "EpicSlot", 
    "EventRoster", 
    "MapBoxRoster", 
    "RosterSlot10", 
    "RosterSlot11", 
    "RosterSlot6", 
    "RosterSlot8", 
    "SpecRoster", 
    "SquadRoster", 
    "UnitRoster", 
    "UnitRosterSlot", 
    "absolute_import"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_CLOSED_SLOTS", 
    "MAX_EMPTY_SLOTS", 
    "MAX_LEGIONARIES_COUNT", 
    "MAX_SLOTS", 
    "MAX_UNIT_ASSEMBLER_ARTY", 
    "MAX_UNIT_POINTS_SUM", 
    "MAX_VEHICLES", 
    "MIN_UNIT_POINTS_SUM", 
    "MIN_VEHICLES", 
    "SLOT_TYPE", 
    "_BaseUnitRoster__checkVehicleForUnitSlot", 
    "checkVehicle", 
    "checkVehicleLevel", 
    "checkVehicleList", 
    "getLegionariesMaxCount", 
    "getPacked", 
    "isDefaultSlot", 
    "matchVehicleList", 
    "matchVehicleListByLevel", 
    "matchVehicleListToSlotList", 
    "pack", 
    "unpack"
  ], 
  "bases": []
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr, unitSlotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRoster.checkVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRoster.checkVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRoster.checkVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRoster.getLegionariesMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRoster.getPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRoster.isDefaultSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRoster.matchVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRoster.matchVehicleListByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescrList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRoster.matchVehicleListToSlotList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRoster.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRoster.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_LIMITS_PACK_FORMAT", 
    "_ROSTER_LIMIT_INDICES", 
    "_ROSTER_LIMIT_NAMES", 
    "_checkVehicleClass", 
    "_checkVehicleNation", 
    "_checkVehicleType", 
    "_packLimit", 
    "_unpackLimit", 
    "checkVehicle", 
    "checkVehicleLevel", 
    "get", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterLimits._checkVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleClassIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRosterLimits._checkVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNationIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRosterLimits._checkVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRosterLimits._packLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limitName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterLimits._unpackLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limitName, packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterLimits.checkVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRosterLimits.checkVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleClassIdx, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRosterLimits.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterLimits.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterLimits.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_LEVELS", 
    "DEFAULT_NATIONS", 
    "DEFAULT_VEHICLE_CLASSES", 
    "NATION_MASK_POWER", 
    "VEH_CLASS_MASK_POWER", 
    "_BaseUnitRosterSlot__EXACT_TYPE_PREFIX", 
    "_VEHICLE_MASKS", 
    "_VEHICLE_MASKS_SIZE", 
    "_VEHICLE_TYPE", 
    "_VEHICLE_TYPE_SIZE", 
    "checkVehicle", 
    "getPackSize", 
    "isNationMaskFull", 
    "isVehClassMaskFull", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterSlot.checkVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### unit_roster_config.BaseUnitRosterSlot.getPackSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (firstByte)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterSlot.isNationMaskFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterSlot.isVehClassMaskFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterSlot.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BaseUnitRosterSlot.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BattleRoyaleRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Battle Logic, Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BattleRoyaleRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BattleRoyaleRoster"
}

**Additional Topics:** Battle Logic, Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.BattleRoyaleRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.BattleRoyaleRoster"
}

**Additional Topics:** Battle Logic, Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7LightRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7LightRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.Comp7LightRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7LightRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.Comp7LightRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7LightSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7Roster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7Roster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.Comp7Roster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7Roster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.Comp7Roster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.Comp7Slot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.EpicRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "MIN_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.EpicRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.EpicRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.EpicRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.EpicRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.EpicSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.EventRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Events and Handlers, Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.EventRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.EventRoster"
}

**Additional Topics:** Events and Handlers, Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.EventRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.EventRoster"
}

**Additional Topics:** Events and Handlers, Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.MapBoxRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.MapBoxRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.MapBoxRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.MapBoxRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.MapBoxRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.RosterSlot10

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.RosterSlot11

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.RosterSlot6

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.RosterSlot8

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.SpecRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_UNIT_POINTS_SUM", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.SpecRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.SpecRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.SpecRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.SpecRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.SquadRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.SquadRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.SquadRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.SquadRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.SquadRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.UnitRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_CLOSED_SLOTS", 
    "MAX_SLOTS", 
    "MAX_UNIT_ASSEMBLER_ARTY", 
    "MAX_UNIT_POINTS_SUM", 
    "MIN_UNIT_POINTS_SUM", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.UnitRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.UnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.UnitRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_roster_config.UnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### unit_roster_config.UnitRosterSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

## Relationships

- unit_roster_config.UnitRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.UnitRoster - **DECLARES_METHOD** -> unit_roster_config.UnitRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.UnitRoster - **DECLARES_METHOD** -> unit_roster_config.UnitRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.BattleRoyaleRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.BattleRoyaleRoster - **DECLARES_METHOD** -> unit_roster_config.BattleRoyaleRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.BattleRoyaleRoster - **DECLARES_METHOD** -> unit_roster_config.BattleRoyaleRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.EpicSlot - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.EventRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.EventRoster - **DECLARES_METHOD** -> unit_roster_config.EventRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.EventRoster - **DECLARES_METHOD** -> unit_roster_config.EventRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.RosterSlot6 - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.EpicRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.EpicRoster - **DECLARES_METHOD** -> unit_roster_config.EpicRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.EpicRoster - **DECLARES_METHOD** -> unit_roster_config.EpicRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.Comp7LightSlot - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.BaseUnitRosterLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits.checkVehicle (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits._checkVehicleClass (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits.checkVehicleLevel (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits.unpack (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits.get (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits._checkVehicleNation (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits._packLimit (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits._unpackLimit (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits._checkVehicleType (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterLimits.pack (Runtime class dictionary)
- unit_roster_config.Comp7Roster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.Comp7Roster - **DECLARES_METHOD** -> unit_roster_config.Comp7Roster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.Comp7Roster - **DECLARES_METHOD** -> unit_roster_config.Comp7Roster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.RosterSlot8 - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.SpecRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.SpecRoster - **DECLARES_METHOD** -> unit_roster_config.SpecRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.SpecRoster - **DECLARES_METHOD** -> unit_roster_config.SpecRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.SquadRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.SquadRoster - **DECLARES_METHOD** -> unit_roster_config.SquadRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.SquadRoster - **DECLARES_METHOD** -> unit_roster_config.SquadRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.Comp7LightRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.Comp7LightRoster - **DECLARES_METHOD** -> unit_roster_config.Comp7LightRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.Comp7LightRoster - **DECLARES_METHOD** -> unit_roster_config.Comp7LightRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.RosterSlot10 - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.RosterSlot11 - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.checkVehicleList (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.matchVehicleListToSlotList (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.checkVehicle (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.getPacked (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.checkVehicleLevel (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.matchVehicleListByLevel (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.unpack (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.getLegionariesMaxCount (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.isDefaultSlot (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.matchVehicleList (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRoster.pack (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- unit_roster_config.BaseUnitRosterSlot - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterSlot.checkVehicle (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterSlot.unpack (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterSlot.isVehClassMaskFull (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterSlot.isNationMaskFull (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterSlot.getPackSize (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot - **DECLARES_METHOD** -> unit_roster_config.BaseUnitRosterSlot.pack (Runtime class dictionary)
- unit_roster_config.UnitRosterSlot - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.MapBoxRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.MapBoxRoster - **DECLARES_METHOD** -> unit_roster_config.MapBoxRoster.SLOT_TYPE (Runtime class dictionary)
- unit_roster_config.MapBoxRoster - **DECLARES_METHOD** -> unit_roster_config.MapBoxRoster.LIMITS_TYPE (Runtime class dictionary)
- unit_roster_config.Comp7Slot - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)