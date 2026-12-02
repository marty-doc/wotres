# vehicle_extras_battle_royale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/vehicle_extras_battle_royale
- **Objects:** 17
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_extras_battle_royale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/vehicle_extras_battle_royale.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AfterburningBattleRoyale", 
    "EntityExtra", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.AfterburningBattleRoyale

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cleanup", 
    "_start"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.AfterburningBattleRoyale._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.AfterburningBattleRoyale"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.AfterburningBattleRoyale._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.AfterburningBattleRoyale"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_cleanup", 
    "_newData", 
    "_raiseWrongConfig", 
    "_readConfig", 
    "_start", 
    "_update", 
    "index", 
    "isRunningFor", 
    "name", 
    "prerequisites", 
    "startFor", 
    "stop", 
    "stopFor", 
    "updateFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra._newData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra._raiseWrongConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### vehicle_extras_battle_royale.EntityExtra._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### vehicle_extras_battle_royale.EntityExtra._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra.isRunningFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra.startFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra.stopFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### vehicle_extras_battle_royale.EntityExtra.updateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

## Relationships

- vehicle_extras_battle_royale.EntityExtra - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra._update (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra._raiseWrongConfig (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra.prerequisites (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra.stopFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra.stop (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra._cleanup (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra.updateFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra._start (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra.startFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra.isRunningFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra._newData (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra - **DECLARES_METHOD** -> vehicle_extras_battle_royale.EntityExtra._readConfig (Runtime class dictionary)
- vehicle_extras_battle_royale.AfterburningBattleRoyale - **INHERITS** -> helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras_battle_royale.AfterburningBattleRoyale - **DECLARES_METHOD** -> vehicle_extras_battle_royale.AfterburningBattleRoyale._cleanup (Runtime class dictionary)
- vehicle_extras_battle_royale.AfterburningBattleRoyale - **DECLARES_METHOD** -> vehicle_extras_battle_royale.AfterburningBattleRoyale._start (Runtime class dictionary)