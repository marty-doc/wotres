# visual_script.general

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.general
- **Objects:** 29
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.general

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/general.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Block", 
    "GenerateUniqueString", 
    "InitParam", 
    "ResourceSelector", 
    "SLOT_TYPE", 
    "absolute_import", 
    "genUUID", 
    "makeResEditorData"
  ]
}

### visual_script.general.Block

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

### visual_script.general.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Controls and Input

### visual_script.general.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.general.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.general.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Localization and Text

### visual_script.general.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.general.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.general.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Security and Validation

### visual_script.general.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.Block"
}

**Additional Topics:** Security and Validation

### visual_script.general.GenerateUniqueString

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getData", 
    "blockCategory", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Missions and Objectives

### visual_script.general.GenerateUniqueString._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.GenerateUniqueString"
}

**Additional Topics:** Missions and Objectives

### visual_script.general.GenerateUniqueString.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.GenerateUniqueString"
}

**Additional Topics:** Missions and Objectives

### visual_script.general.GenerateUniqueString.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.GenerateUniqueString"
}

**Additional Topics:** Missions and Objectives

### visual_script.general.InitParam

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

### visual_script.general.ResourceSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Resources and Configuration

### visual_script.general.ResourceSelector._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.ResourceSelector"
}

**Additional Topics:** Resources and Configuration

### visual_script.general.ResourceSelector.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.general.ResourceSelector"
}

**Additional Topics:** Resources and Configuration

### visual_script.general.SLOT_TYPE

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

### visual_script.general.genUUID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.general.makeResEditorData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path, *extensions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- visual_script.general.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.general.GenerateUniqueString - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.general.GenerateUniqueString - **DECLARES_METHOD** -> visual_script.general.GenerateUniqueString.blockCategory (Runtime class dictionary)
- visual_script.general.GenerateUniqueString - **DECLARES_METHOD** -> visual_script.general.GenerateUniqueString._getData (Runtime class dictionary)
- visual_script.general.GenerateUniqueString - **DECLARES_METHOD** -> visual_script.general.GenerateUniqueString.blockIcon (Runtime class dictionary)
- visual_script.general.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.general.ResourceSelector - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.general.ResourceSelector - **DECLARES_METHOD** -> visual_script.general.ResourceSelector._exec (Runtime class dictionary)
- visual_script.general.ResourceSelector - **DECLARES_METHOD** -> visual_script.general.ResourceSelector.initParams (Runtime class dictionary)
- visual_script.general.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block._getInitParams (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.onStartScript (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.blockId (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.validateAllRequired (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.validate (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block._writeLog (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.planName (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block._getSlots (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.onFinishScript (Runtime class dictionary)
- visual_script.general.Block - **DECLARES_METHOD** -> visual_script.general.Block.captionText (Runtime class dictionary)