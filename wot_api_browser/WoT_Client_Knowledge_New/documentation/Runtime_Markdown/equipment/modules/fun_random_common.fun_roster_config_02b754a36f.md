# fun_random_common.fun_roster_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random_common.fun_roster_config
- **Objects:** 29
- **Updated:** 2026-12-02 10:59:57

## Objects

### fun_random_common.fun_roster_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/common/fun_random_common/fun_roster_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseUnitRoster", 
    "BaseUnitRosterLimits", 
    "FunRandomRoster", 
    "RosterSlot11", 
    "absolute_import"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRoster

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

### fun_random_common.fun_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr, unitSlotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRoster.checkVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRoster.checkVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRoster.checkVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRoster.getLegionariesMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRoster.getPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRoster.isDefaultSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRoster.matchVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRoster.matchVehicleListByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescrList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRoster.matchVehicleListToSlotList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRoster.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRoster.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRosterLimits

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

### fun_random_common.fun_roster_config.BaseUnitRosterLimits._checkVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleClassIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRosterLimits._checkVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNationIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRosterLimits._checkVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRosterLimits._packLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limitName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRosterLimits._unpackLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limitName, packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRosterLimits.checkVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRosterLimits.checkVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleClassIdx, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### fun_random_common.fun_roster_config.BaseUnitRosterLimits.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRosterLimits.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.BaseUnitRosterLimits.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.BaseUnitRosterLimits"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.FunRandomRoster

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

### fun_random_common.fun_roster_config.FunRandomRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.FunRandomRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.FunRandomRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_roster_config.FunRandomRoster"
}

**Additional Topics:** Matchmaker and Matchmaking, Resources and Configuration

### fun_random_common.fun_roster_config.RosterSlot11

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

- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits.checkVehicle (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits._checkVehicleClass (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits.checkVehicleLevel (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits.unpack (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits.get (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits._checkVehicleNation (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits._packLimit (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits._unpackLimit (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits._checkVehicleType (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRosterLimits - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRosterLimits.pack (Runtime class dictionary)
- fun_random_common.fun_roster_config.FunRandomRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- fun_random_common.fun_roster_config.FunRandomRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.FunRandomRoster.SLOT_TYPE (Runtime class dictionary)
- fun_random_common.fun_roster_config.FunRandomRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.FunRandomRoster.LIMITS_TYPE (Runtime class dictionary)
- fun_random_common.fun_roster_config.RosterSlot11 - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.checkVehicleList (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.matchVehicleListToSlotList (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.checkVehicle (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.getPacked (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.checkVehicleLevel (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.matchVehicleListByLevel (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.unpack (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.getLegionariesMaxCount (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.isDefaultSlot (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.matchVehicleList (Runtime class dictionary)
- fun_random_common.fun_roster_config.BaseUnitRoster - **DECLARES_METHOD** -> fun_random_common.fun_roster_config.BaseUnitRoster.pack (Runtime class dictionary)