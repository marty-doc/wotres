# visual_script.ability_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.ability_common
- **Objects:** 16
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.ability_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/ability_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EQUIPMENT_ERROR_STATES", 
    "EQUIPMENT_STAGES", 
    "EquipmentErrorState", 
    "Stage", 
    "VScriptEnum", 
    "absolute_import", 
    "typing"
  ]
}

### visual_script.ability_common.EQUIPMENT_ERROR_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "ALREADY_ACTIVATED", 
    "CANNOT_BE_ACTIVATED", 
    "CAN_BE_ACTIVATED", 
    "GUN_TEMPERATURE_LOW", 
    "NOT_SUITABLE_LOADING_STATE", 
    "NO_DAMAGED_ENEMY_VEHICLES", 
    "VEHICLE_IS_NOT_DAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.ability_common.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### visual_script.ability_common.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.EQUIPMENT_STAGES"
}

### visual_script.ability_common.EquipmentErrorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.ability_common.EquipmentErrorState.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.EquipmentErrorState"
}

### visual_script.ability_common.EquipmentErrorState.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.EquipmentErrorState"
}

### visual_script.ability_common.Stage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.ability_common.Stage.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.Stage"
}

### visual_script.ability_common.Stage.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.Stage"
}

### visual_script.ability_common.VScriptEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.ability_common.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

## Relationships

- visual_script.ability_common.EquipmentErrorState - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.ability_common.EquipmentErrorState - **DECLARES_METHOD** -> visual_script.ability_common.EquipmentErrorState.vs_name (Runtime class dictionary)
- visual_script.ability_common.EquipmentErrorState - **DECLARES_METHOD** -> visual_script.ability_common.EquipmentErrorState.vs_enum (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.ability_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.ability_common.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.ability_common.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.ability_common.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.ability_common.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.ability_common.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.ability_common.EQUIPMENT_ERROR_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.ability_common.EQUIPMENT_STAGES - **DECLARES_METHOD** -> visual_script.ability_common.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- visual_script.ability_common - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script.ability_common.Stage - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.ability_common.Stage - **DECLARES_METHOD** -> visual_script.ability_common.Stage.vs_name (Runtime class dictionary)
- visual_script.ability_common.Stage - **DECLARES_METHOD** -> visual_script.ability_common.Stage.vs_enum (Runtime class dictionary)