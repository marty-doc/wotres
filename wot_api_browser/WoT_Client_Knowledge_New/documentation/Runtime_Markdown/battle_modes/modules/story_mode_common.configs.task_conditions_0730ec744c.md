# story_mode_common.configs.task_conditions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode_common.configs.task_conditions
- **Objects:** 6
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.configs.task_conditions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/configs/task_conditions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "SLOT_TYPE", 
    "TaskConditionType", 
    "_VALUE_FIELD_BY_TYPE", 
    "_VSE_SLOT_BY_TYPE", 
    "absolute_import", 
    "enum", 
    "fields"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.task_conditions.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.task_conditions.TaskConditionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FLOAT", 
    "INT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getSchemaFieldType", 
    "getVseSlotType"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.task_conditions.TaskConditionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.task_conditions.TaskConditionType"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.task_conditions.TaskConditionType.getSchemaFieldType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.task_conditions.TaskConditionType"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.task_conditions.TaskConditionType.getVseSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.task_conditions.TaskConditionType"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

## Relationships

- story_mode_common.configs.task_conditions - **IMPORTS** -> enum (Runtime module namespace reference)
- story_mode_common.configs.task_conditions - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- story_mode_common.configs.task_conditions.TaskConditionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.task_conditions.TaskConditionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.configs.task_conditions.TaskConditionType - **DECLARES_METHOD** -> story_mode_common.configs.task_conditions.TaskConditionType._member_type_ (Runtime class dictionary)
- story_mode_common.configs.task_conditions.TaskConditionType - **DECLARES_METHOD** -> story_mode_common.configs.task_conditions.TaskConditionType.getVseSlotType (Runtime class dictionary)
- story_mode_common.configs.task_conditions.TaskConditionType - **DECLARES_METHOD** -> story_mode_common.configs.task_conditions.TaskConditionType.getSchemaFieldType (Runtime class dictionary)
- story_mode_common.configs.task_conditions.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)