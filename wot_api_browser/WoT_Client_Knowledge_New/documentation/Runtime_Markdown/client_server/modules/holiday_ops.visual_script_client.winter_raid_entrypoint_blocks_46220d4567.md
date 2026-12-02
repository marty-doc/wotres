# holiday_ops.visual_script_client.winter_raid_entrypoint_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops.visual_script_client.winter_raid_entrypoint_blocks
- **Objects:** 46
- **Updated:** 2026-12-02 11:19:54

## Objects

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "EntrypointState", 
    "GetWinterRaidState", 
    "NewYearMeta", 
    "OnWinterRaidStateChanged", 
    "PeriodType", 
    "VScriptEnum", 
    "WinterRaidEntrypointStateEnum", 
    "_getEntrypointState", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "grinch_skeletons_battle_controller", 
    "grinch_skeletons_progression_controller", 
    "periodic_battles_models", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.ASPECT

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "OPEN", 
    "POST_BATTLES", 
    "PRE_BATTLES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState._member_type_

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
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetWinterRaidState__grinchCtrl", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnWinterRaidStateChanged__grinchCtrl", 
    "onFinishScript", 
    "onStartScript", 
    "update"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks._getEntrypointState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (grinchCtrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.update (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks - **IMPORTS** -> grinch.skeletons.battle_controller (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks - **IMPORTS** -> gui.periodic_battles.models (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.slotType (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_enum (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_aspects (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.slotType (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType._member_type_ (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockCategory (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockColor (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockAspects (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockIcon (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks - **IMPORTS** -> grinch_progression.skeletons.game_controller (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState - **INHERITS** -> holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState._member_type_ (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getInitParams (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.blockId (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validateAllRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validate (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._writeLog (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.planName (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block - **DECLARES_METHOD** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.captionText (Runtime class dictionary)