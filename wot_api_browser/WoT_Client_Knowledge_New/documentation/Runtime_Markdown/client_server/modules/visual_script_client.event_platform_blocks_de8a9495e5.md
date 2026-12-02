# visual_script_client.event_platform_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.event_platform_blocks
- **Objects:** 49
- **Updated:** 2026-12-02 11:23:36

## Objects

### visual_script_client.event_platform_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/event_platform_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ASPECT", 
    "AddMarkerAtPoint", 
    "Avatar", 
    "Block", 
    "EventPlatformMeta", 
    "InitParam", 
    "Math", 
    "Meta", 
    "RemoveMarkerAtPoint", 
    "SLOT_TYPE", 
    "absolute_import", 
    "battle_session", 
    "dependency", 
    "dependencyImporter", 
    "range"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.ASPECT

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.AddMarkerAtPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockIcon", 
    "guiSessionProvider"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.event_platform_blocks.EventPlatformMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### visual_script_client.event_platform_blocks.AddMarkerAtPoint._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.AddMarkerAtPoint"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### visual_script_client.event_platform_blocks.AddMarkerAtPoint.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.AddMarkerAtPoint"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### visual_script_client.event_platform_blocks.Block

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Platform and System Integration

### visual_script_client.event_platform_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Platform and System Integration

### visual_script_client.event_platform_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Security and Validation

### visual_script_client.event_platform_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Security and Validation

### visual_script_client.event_platform_blocks.EventPlatformMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.EventPlatformMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.EventPlatformMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.EventPlatformMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.EventPlatformMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.EventPlatformMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.EventPlatformMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.InitParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_execute", 
    "blockIcon", 
    "guiSessionProvider", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.event_platform_blocks.EventPlatformMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.RemoveMarkerAtPoint"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.RemoveMarkerAtPoint"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.RemoveMarkerAtPoint"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### visual_script_client.event_platform_blocks.SLOT_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.event_platform_blocks.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

## Relationships

- visual_script_client.event_platform_blocks.EventPlatformMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.EventPlatformMeta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.EventPlatformMeta.blockAspects (Runtime class dictionary)
- visual_script_client.event_platform_blocks.EventPlatformMeta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.EventPlatformMeta.blockCategory (Runtime class dictionary)
- visual_script_client.event_platform_blocks.EventPlatformMeta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.EventPlatformMeta.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint - **INHERITS** -> visual_script_client.event_platform_blocks.EventPlatformMeta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.AddMarkerAtPoint._execute (Runtime class dictionary)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.AddMarkerAtPoint.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint - **INHERITS** -> visual_script_client.event_platform_blocks.EventPlatformMeta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.RemoveMarkerAtPoint._execute (Runtime class dictionary)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.initParams (Runtime class dictionary)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- visual_script_client.event_platform_blocks.range - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.range.count (Runtime class dictionary)
- visual_script_client.event_platform_blocks.range - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.range.index (Runtime class dictionary)
- visual_script_client.event_platform_blocks.range - **DECLARES_PROPERTY** -> visual_script_client.event_platform_blocks.range.stop (Runtime property descriptor)
- visual_script_client.event_platform_blocks.range - **DECLARES_PROPERTY** -> visual_script_client.event_platform_blocks.range.start (Runtime property descriptor)
- visual_script_client.event_platform_blocks.range - **DECLARES_PROPERTY** -> visual_script_client.event_platform_blocks.range.step (Runtime property descriptor)
- visual_script_client.event_platform_blocks.range - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.range._newrange__getitem_slice (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.event_platform_blocks - **IMPORTS** -> Math (Runtime module namespace reference)
- visual_script_client.event_platform_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.event_platform_blocks - **IMPORTS** -> skeletons.gui.battle_session (Runtime module namespace reference)
- visual_script_client.event_platform_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block - **DECLARES_METHOD** -> visual_script_client.event_platform_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.event_platform_blocks - **IMPORTS** -> Avatar (Runtime module namespace reference)