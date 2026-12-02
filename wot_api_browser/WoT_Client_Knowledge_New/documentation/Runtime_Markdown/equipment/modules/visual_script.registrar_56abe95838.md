# visual_script.registrar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.registrar
- **Objects:** 60
- **Updated:** 2026-12-02 11:23:34

## Objects

### visual_script.registrar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/registrar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Block", 
    "VSBlockRegistrar", 
    "VScriptContext", 
    "VScriptEnum", 
    "VScriptStruct", 
    "VScriptType", 
    "_collectContextMetaData", 
    "_findVScriptConponentsInModule", 
    "absolute_import", 
    "inspect"
  ]
}

### visual_script.registrar.Block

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

### visual_script.registrar.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Controls and Input

### visual_script.registrar.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.registrar.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.registrar.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Localization and Text

### visual_script.registrar.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.registrar.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.registrar.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

### visual_script.registrar.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Security and Validation

### visual_script.registrar.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.Block"
}

**Additional Topics:** Security and Validation

### visual_script.registrar.VSBlockRegistrar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "aspects", 
    "getBlocks", 
    "getContexts", 
    "getEnums", 
    "getStructs", 
    "getTypes", 
    "regBlock", 
    "regBlocksFromModule", 
    "regContext", 
    "regType", 
    "regTypesFromModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.registrar.VSBlockRegistrar.aspects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.getBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.getContexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

**Additional Topics:** Localization and Text

### visual_script.registrar.VSBlockRegistrar.getEnums

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.getStructs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.regBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.regBlocksFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.regContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

**Additional Topics:** Localization and Text

### visual_script.registrar.VSBlockRegistrar.regType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VSBlockRegistrar.regTypesFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script.registrar.VScriptContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.registrar.VScriptContext._is_sub_class_of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cls_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.registrar.VScriptContext._vse_aspect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.registrar.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.registrar.VScriptContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptContext"
}

**Additional Topics:** Damage and Destruction, Localization and Text

### visual_script.registrar.VScriptContext.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.registrar.VScriptEnum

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

### visual_script.registrar.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptEnum"
}

### visual_script.registrar.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptEnum"
}

### visual_script.registrar.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptEnum"
}

### visual_script.registrar.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptEnum"
}

### visual_script.registrar.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptEnum"
}

### visual_script.registrar.VScriptStruct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_fields", 
    "vs_module", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.registrar.VScriptStruct.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptStruct"
}

### visual_script.registrar.VScriptStruct.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptStruct"
}

### visual_script.registrar.VScriptStruct.vs_module

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptStruct"
}

### visual_script.registrar.VScriptStruct.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptStruct"
}

### visual_script.registrar.VScriptType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_editor", 
    "vs_equals", 
    "vs_fromString", 
    "vs_iconConnected", 
    "vs_iconDisconnected", 
    "vs_name", 
    "vs_pyType", 
    "vs_toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.registrar.VScriptType.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_connectionColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

**Additional Topics:** Networking and Protocols

### visual_script.registrar.VScriptType.vs_editor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_equals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, str_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_iconConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_iconDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_pyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar.VScriptType.vs_toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.registrar.VScriptType"
}

### visual_script.registrar._collectContextMetaData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.registrar._findVScriptConponentsInModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module, cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- visual_script.registrar.VScriptType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_iconConnected (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_toString (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.slotType (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_equals (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_name (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_aspects (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_fromString (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_pyType (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_editor (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_connectionColor (Runtime class dictionary)
- visual_script.registrar.VScriptType - **DECLARES_METHOD** -> visual_script.registrar.VScriptType.vs_iconDisconnected (Runtime class dictionary)
- visual_script.registrar.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.registrar.VScriptEnum - **DECLARES_METHOD** -> visual_script.registrar.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.registrar.VScriptEnum - **DECLARES_METHOD** -> visual_script.registrar.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.registrar.VScriptEnum - **DECLARES_METHOD** -> visual_script.registrar.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.registrar.VScriptEnum - **DECLARES_METHOD** -> visual_script.registrar.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.registrar.VScriptEnum - **DECLARES_METHOD** -> visual_script.registrar.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.registrar - **IMPORTS** -> inspect (Runtime module namespace reference)
- visual_script.registrar.VScriptContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.registrar.VScriptContext - **DECLARES_METHOD** -> visual_script.registrar.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.registrar.VScriptContext - **DECLARES_PROPERTY** -> visual_script.registrar.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.registrar.VScriptContext - **DECLARES_METHOD** -> visual_script.registrar.VScriptContext.destroy (Runtime class dictionary)
- visual_script.registrar.VScriptContext - **DECLARES_METHOD** -> visual_script.registrar.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_PROPERTY** -> visual_script.registrar.VSBlockRegistrar.aspects (Runtime property descriptor)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.getEnums (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.regBlock (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.getStructs (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.getContexts (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.regType (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.getTypes (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.regContext (Runtime class dictionary)
- visual_script.registrar.VSBlockRegistrar - **DECLARES_METHOD** -> visual_script.registrar.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- visual_script.registrar.VScriptStruct - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.registrar.VScriptStruct - **DECLARES_METHOD** -> visual_script.registrar.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.registrar.VScriptStruct - **DECLARES_METHOD** -> visual_script.registrar.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.registrar.VScriptStruct - **DECLARES_METHOD** -> visual_script.registrar.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.registrar.VScriptStruct - **DECLARES_METHOD** -> visual_script.registrar.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.registrar.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block._getInitParams (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.onStartScript (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.blockId (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.validateAllRequired (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.validate (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block._writeLog (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.planName (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block._getSlots (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.onFinishScript (Runtime class dictionary)
- visual_script.registrar.Block - **DECLARES_METHOD** -> visual_script.registrar.Block.captionText (Runtime class dictionary)