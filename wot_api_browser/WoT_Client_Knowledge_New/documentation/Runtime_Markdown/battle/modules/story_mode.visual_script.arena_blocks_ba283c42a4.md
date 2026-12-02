# story_mode.visual_script.arena_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.visual_script.arena_blocks
- **Objects:** 32
- **Updated:** 2026-12-02 11:23:03

## Objects

### story_mode.visual_script.arena_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/visual_script/arena_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ASPECT", 
    "ArenaMeta", 
    "Block", 
    "GetStoryModeDifficulty", 
    "MissionId", 
    "MissionsDifficulty", 
    "SLOT_TYPE", 
    "absolute_import", 
    "dependencyImporter", 
    "story_mode_missions"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.ArenaMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.ArenaMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.ArenaMeta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.ArenaMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.ArenaMeta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.ArenaMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.ArenaMeta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### story_mode.visual_script.arena_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.visual_script.arena_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.visual_script.arena_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.visual_script.arena_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### story_mode.visual_script.arena_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.Block"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### story_mode.visual_script.arena_blocks.GetStoryModeDifficulty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getResult", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.GetStoryModeDifficulty._getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.GetStoryModeDifficulty"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.GetStoryModeDifficulty.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.GetStoryModeDifficulty"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.MissionId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.visual_script.arena_blocks.MissionId._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.MissionId"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.visual_script.arena_blocks.MissionsDifficulty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.visual_script.arena_blocks.MissionsDifficulty._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.arena_blocks.MissionsDifficulty"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.visual_script.arena_blocks.SLOT_TYPE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.visual_script.arena_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- story_mode.visual_script.arena_blocks.MissionsDifficulty - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.MissionsDifficulty - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.MissionsDifficulty - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.MissionsDifficulty._member_type_ (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.MissionId - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.MissionId._member_type_ (Runtime class dictionary)
- story_mode.visual_script.arena_blocks - **IMPORTS** -> story_mode_common.configs.story_mode_missions (Runtime module namespace reference)
- story_mode.visual_script.arena_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.GetStoryModeDifficulty - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.GetStoryModeDifficulty - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.GetStoryModeDifficulty - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.GetStoryModeDifficulty._getResult (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.GetStoryModeDifficulty - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.GetStoryModeDifficulty.blockAspects (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block._getInitParams (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.onStartScript (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.blockId (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.validateAllRequired (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.validate (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block._writeLog (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.planName (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block._getSlots (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.Block.captionText (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.ArenaMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- story_mode.visual_script.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- story_mode.visual_script.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> story_mode.visual_script.arena_blocks.ArenaMeta.blockIcon (Runtime class dictionary)