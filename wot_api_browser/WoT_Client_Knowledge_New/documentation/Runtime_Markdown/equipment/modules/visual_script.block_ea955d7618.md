# visual_script.block

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.block
- **Objects:** 51
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.block

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/block.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "Any", 
    "BLOCK_MODE", 
    "Block", 
    "DataInputSlot", 
    "DataOutputSlot", 
    "EventInputSlot", 
    "EventOutputSlot", 
    "InitParam", 
    "List", 
    "Meta", 
    "Sequence", 
    "absolute_import", 
    "buildStrKeysValue", 
    "makeResEditorData", 
    "map"
  ]
}

### visual_script.block.ASPECT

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

### visual_script.block.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.block.BLOCK_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CAN_BE_CONST_EXPR", 
    "DEPRECATED", 
    "DEV", 
    "HIDE_FROM_LIB", 
    "NONE", 
    "UNIQUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.block.Block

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

### visual_script.block.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Controls and Input

### visual_script.block.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.block.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.block.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Localization and Text

### visual_script.block.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.block.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.block.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Security and Validation

### visual_script.block.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Block"
}

**Additional Topics:** Security and Validation

### visual_script.block.DataInputSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getValue", 
    "hasValue", 
    "isConstValue", 
    "setDefaultValue", 
    "setEditorData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Controls and Input

### visual_script.block.DataInputSlot.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.DataInputSlot"
}

**Additional Topics:** Controls and Input

### visual_script.block.DataInputSlot.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.DataInputSlot"
}

**Additional Topics:** Controls and Input

### visual_script.block.DataInputSlot.isConstValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.DataInputSlot"
}

**Additional Topics:** Controls and Input

### visual_script.block.DataInputSlot.setDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.DataInputSlot"
}

**Additional Topics:** Controls and Input

### visual_script.block.DataInputSlot.setEditorData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (editorData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.DataInputSlot"
}

**Additional Topics:** Controls and Input

### visual_script.block.DataOutputSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.block.DataOutputSlot.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.DataOutputSlot"
}

### visual_script.block.EventInputSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.block.EventOutputSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "call", 
    "setEditorData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### visual_script.block.EventOutputSlot.call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.EventOutputSlot"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### visual_script.block.EventOutputSlot.setEditorData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, editorData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.EventOutputSlot"
}

**Additional Topics:** Events and Handlers

### visual_script.block.InitParam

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

### visual_script.block.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### visual_script.block.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.List"
}

### visual_script.block.Meta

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

### visual_script.block.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.block.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### visual_script.block.Sequence._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.Sequence"
}

### visual_script.block.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.block.makeResEditorData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path, *extensions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.block.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment

### visual_script.block.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.block.map"
}

**Additional Topics:** Maps and Environment

## Relationships

- visual_script.block.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.map - **DECLARES_METHOD** -> visual_script.block.map.next (Runtime class dictionary)
- visual_script.block.EventOutputSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.EventOutputSlot - **DECLARES_METHOD** -> visual_script.block.EventOutputSlot.call (Runtime class dictionary)
- visual_script.block.EventOutputSlot - **DECLARES_METHOD** -> visual_script.block.EventOutputSlot.setEditorData (Runtime class dictionary)
- visual_script.block.Sequence - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- visual_script.block.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- visual_script.block.Sequence - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- visual_script.block.Sequence - **INHERITS** -> typing.Container (Runtime class __bases__)
- visual_script.block.Sequence - **DECLARES_METHOD** -> visual_script.block.Sequence._gorg (Runtime class dictionary)
- visual_script.block.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- visual_script.block.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- visual_script.block.List - **DECLARES_METHOD** -> visual_script.block.List._gorg (Runtime class dictionary)
- visual_script.block.BLOCK_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.blockCategory (Runtime class dictionary)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.blockName (Runtime class dictionary)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.blockIcon (Runtime class dictionary)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.blockAspects (Runtime class dictionary)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.mode (Runtime class dictionary)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.blockColor (Runtime class dictionary)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.blockModule (Runtime class dictionary)
- visual_script.block.Meta - **DECLARES_METHOD** -> visual_script.block.Meta.initParams (Runtime class dictionary)
- visual_script.block.EventInputSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.DataInputSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.DataInputSlot - **DECLARES_METHOD** -> visual_script.block.DataInputSlot.isConstValue (Runtime class dictionary)
- visual_script.block.DataInputSlot - **DECLARES_METHOD** -> visual_script.block.DataInputSlot.setDefaultValue (Runtime class dictionary)
- visual_script.block.DataInputSlot - **DECLARES_METHOD** -> visual_script.block.DataInputSlot.hasValue (Runtime class dictionary)
- visual_script.block.DataInputSlot - **DECLARES_METHOD** -> visual_script.block.DataInputSlot.setEditorData (Runtime class dictionary)
- visual_script.block.DataInputSlot - **DECLARES_METHOD** -> visual_script.block.DataInputSlot.getValue (Runtime class dictionary)
- visual_script.block.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block._getInitParams (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.onStartScript (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.blockId (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.validateAllRequired (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.validate (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block._writeLog (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.planName (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block._getSlots (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.onFinishScript (Runtime class dictionary)
- visual_script.block.Block - **DECLARES_METHOD** -> visual_script.block.Block.captionText (Runtime class dictionary)
- visual_script.block.DataOutputSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.block.DataOutputSlot - **DECLARES_METHOD** -> visual_script.block.DataOutputSlot.setValue (Runtime class dictionary)