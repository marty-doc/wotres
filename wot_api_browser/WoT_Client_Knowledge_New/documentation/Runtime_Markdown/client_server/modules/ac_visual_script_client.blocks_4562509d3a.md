# ac_visual_script_client.blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/ac_visual_script_client.blocks
- **Objects:** 49
- **Updated:** 2026-12-02 10:57:12

## Objects

### ac_visual_script_client.blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/ac_visual_script_client/blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ADIsPreviewVehicleOrStyleSelected", 
    "ADOnPreviewVehicleOrStyleSelected", 
    "ASPECT", 
    "AdventCalendarMeta", 
    "Block", 
    "CurrentVehicle", 
    "IsAdventCalendarAvailable", 
    "Meta", 
    "OnAdventCalendarConfigChanged", 
    "OpenAdventCalendar", 
    "SLOT_TYPE", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "event_dispatcher", 
    "game_controller"
  ]
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ADOnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected._ADOnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ac_visual_script_client.blocks.ASPECT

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

### ac_visual_script_client.blocks.AdventCalendarMeta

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

### ac_visual_script_client.blocks.AdventCalendarMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.AdventCalendarMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.AdventCalendarMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.AdventCalendarMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block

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

### ac_visual_script_client.blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ac_visual_script_client.blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### ac_visual_script_client.blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ac_visual_script_client.blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### ac_visual_script_client.blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### ac_visual_script_client.blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### ac_visual_script_client.blocks.IsAdventCalendarAvailable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsAdventCalendarAvailable__adventController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.IsAdventCalendarAvailable._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.IsAdventCalendarAvailable"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnAdventCalendarConfigChanged__adventController", 
    "_OnAdventCalendarConfigChanged__onConfigChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged._OnAdventCalendarConfigChanged__onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.OnAdventCalendarConfigChanged"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.OnAdventCalendarConfigChanged"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.OnAdventCalendarConfigChanged"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ac_visual_script_client.blocks.OpenAdventCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.OpenAdventCalendar._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ac_visual_script_client.blocks.OpenAdventCalendar"
}

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.SLOT_TYPE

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

**Additional Topics:** Equipment and Consumables

### ac_visual_script_client.blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ac_visual_script_client.blocks.IsAdventCalendarAvailable - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.IsAdventCalendarAvailable - **INHERITS** -> ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.IsAdventCalendarAvailable - **DECLARES_METHOD** -> ac_visual_script_client.blocks.IsAdventCalendarAvailable._execute (Runtime class dictionary)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected - **INHERITS** -> ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onStartScript (Runtime class dictionary)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onFinishScript (Runtime class dictionary)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected._ADOnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected (Runtime class dictionary)
- ac_visual_script_client.blocks - **IMPORTS** -> advent_calendar.skeletons.game_controller (Runtime module namespace reference)
- ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected - **INHERITS** -> ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected - **DECLARES_METHOD** -> ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected._execute (Runtime class dictionary)
- ac_visual_script_client.blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ac_visual_script_client.blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ac_visual_script_client.blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.blockCategory (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.blockName (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.blockIcon (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.blockAspects (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.mode (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.blockColor (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.blockModule (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Meta.initParams (Runtime class dictionary)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged - **INHERITS** -> ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged - **DECLARES_METHOD** -> ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onFinishScript (Runtime class dictionary)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged - **DECLARES_METHOD** -> ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onStartScript (Runtime class dictionary)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged - **DECLARES_METHOD** -> ac_visual_script_client.blocks.OnAdventCalendarConfigChanged._OnAdventCalendarConfigChanged__onConfigChanged (Runtime class dictionary)
- ac_visual_script_client.blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ac_visual_script_client.blocks - **IMPORTS** -> advent_calendar.gui.shared.event_dispatcher (Runtime module namespace reference)
- ac_visual_script_client.blocks.OpenAdventCalendar - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.OpenAdventCalendar - **INHERITS** -> ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.OpenAdventCalendar - **DECLARES_METHOD** -> ac_visual_script_client.blocks.OpenAdventCalendar._execute (Runtime class dictionary)
- ac_visual_script_client.blocks - **IMPORTS** -> CurrentVehicle (Runtime module namespace reference)
- ac_visual_script_client.blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block._getInitParams (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.onStartScript (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.blockId (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block._makeEventInputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.validateAllRequired (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.validate (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block._writeLog (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.planName (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block._getSlots (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block._makeDataInputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.onFinishScript (Runtime class dictionary)
- ac_visual_script_client.blocks.Block - **DECLARES_METHOD** -> ac_visual_script_client.blocks.Block.captionText (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- ac_visual_script_client.blocks.AdventCalendarMeta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.AdventCalendarMeta.blockCategory (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.AdventCalendarMeta.blockColor (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.AdventCalendarMeta.blockAspects (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta - **DECLARES_METHOD** -> ac_visual_script_client.blocks.AdventCalendarMeta.blockIcon (Runtime class dictionary)