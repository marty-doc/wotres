# gui.battle_results.components.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.components.base
- **Objects:** 76
- **Updated:** 2026-12-02 11:04:26

## Objects

### gui.battle_results.components.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DictMeta", 
    "DirectStatsItem", 
    "LOG_WARNING", 
    "ListMeta", 
    "PropertyMeta", 
    "PropertyValue", 
    "ReprInjector", 
    "SoftException", 
    "StatsBlock", 
    "StatsComponent", 
    "StatsComponentError", 
    "StatsItem", 
    "VOMeta", 
    "_getPropertyGetter", 
    "_getPropertySetter", 
    "defaultdict", 
    "inspect", 
    "namedtuple", 
    "operator", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_auto", 
    "_unregistered", 
    "addMeta", 
    "clone", 
    "generateComponents", 
    "generateVO", 
    "getDefault", 
    "isComponentGenerated", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.VOMeta"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta.addMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, meta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DictMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DictMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta.generateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DictMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta.generateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DictMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta.getDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DictMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta.isComponentGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DictMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DictMeta.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DictMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DirectStatsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clone", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DirectStatsItem.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DirectStatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.DirectStatsItem.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.DirectStatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.battle_results.components.base.ListMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_registered", 
    "_runtime", 
    "generateVO", 
    "getDefault", 
    "isComponentGenerated", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.VOMeta"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.ListMeta.generateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.ListMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.ListMeta.getDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.ListMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.ListMeta.isComponentGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.ListMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.ListMeta.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.ListMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_bind", 
    "bind", 
    "clone", 
    "generateComponents", 
    "replace"
  ], 
  "bases": [
    "gui.battle_results.components.base.DictMeta"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyMeta.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.PropertyMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyMeta.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.PropertyMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyMeta.generateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.PropertyMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyMeta.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *replace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.PropertyMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyValue

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PropertyValue(record, reusable)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "record", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyValue._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.PropertyValue"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyValue._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PropertyValue object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.PropertyValue"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyValue._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PropertyValue object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.PropertyValue"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyValue.record

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.base.PropertyValue"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.PropertyValue.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.base.PropertyValue"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.ReprInjector"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.ReprInjector"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.battle_results.components.base.StatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_components", 
    "_field", 
    "_meta", 
    "_path", 
    "_records", 
    "addComponent", 
    "addNextComponent", 
    "clone", 
    "getComponent", 
    "getField", 
    "getNextComponentIndex", 
    "getRecordPath", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsComponent"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.addNextComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *exclude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.getField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.getNextComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.getRecordPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.base.StatsBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addComponent", 
    "clear", 
    "clone", 
    "getComponent", 
    "getField", 
    "getRecordPath", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *exclude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent.getField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent.getRecordPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.base.StatsComponent.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponent.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsComponentError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_convert", 
    "_field", 
    "_path", 
    "_value", 
    "addComponent", 
    "clone", 
    "getComponent", 
    "getField", 
    "getRecordPath", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsComponent"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem.getField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem.getRecordPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.base.StatsItem.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.StatsItem.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.StatsItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_meta", 
    "addMeta", 
    "bind", 
    "clone", 
    "generateComponents", 
    "generateVO", 
    "getDefault", 
    "isComponentGenerated", 
    "registerComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.addMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, meta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.generateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.generateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.getDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.isComponentGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.VOMeta.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.VOMeta"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base._getPropertyGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base._getPropertySetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.base.defaultdict"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.base.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.base.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_results.components.base.defaultdict - **DECLARES_METHOD** -> gui.battle_results.components.base.defaultdict.copy (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta - **INHERITS** -> gui.battle_results.components.base.VOMeta (Runtime class __bases__)
- gui.battle_results.components.base.ListMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.ListMeta.isComponentGenerated (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.ListMeta.getDefault (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.ListMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.ListMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.base - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.battle_results.components.base.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.base.ReprInjector - **DECLARES_METHOD** -> gui.battle_results.components.base.ReprInjector.simple (Runtime class dictionary)
- gui.battle_results.components.base.ReprInjector - **DECLARES_METHOD** -> gui.battle_results.components.base.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_results.components.base.PropertyValue - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.base.PropertyValue - **DECLARES_METHOD** -> gui.battle_results.components.base.PropertyValue._replace (Runtime class dictionary)
- gui.battle_results.components.base.PropertyValue - **DECLARES_METHOD** -> gui.battle_results.components.base.PropertyValue._make (Runtime class dictionary)
- gui.battle_results.components.base.PropertyValue - **DECLARES_PROPERTY** -> gui.battle_results.components.base.PropertyValue.record (Runtime property descriptor)
- gui.battle_results.components.base.PropertyValue - **DECLARES_METHOD** -> gui.battle_results.components.base.PropertyValue._asdict (Runtime class dictionary)
- gui.battle_results.components.base.PropertyValue - **DECLARES_PROPERTY** -> gui.battle_results.components.base.PropertyValue.reusable (Runtime property descriptor)
- gui.battle_results.components.base - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.battle_results.components.base.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_results.components.base.DictMeta - **INHERITS** -> gui.battle_results.components.base.VOMeta (Runtime class __bases__)
- gui.battle_results.components.base.DictMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.DictMeta.clone (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.DictMeta.generateComponents (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.DictMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.DictMeta.isComponentGenerated (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.DictMeta.getDefault (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.DictMeta.addMeta (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.DictMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.base.DirectStatsItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.base.DirectStatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.DirectStatsItem.clone (Runtime class dictionary)
- gui.battle_results.components.base.DirectStatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.DirectStatsItem.setRecord (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponentError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.battle_results.components.base.StatsBlock - **INHERITS** -> gui.battle_results.components.base.StatsComponent (Runtime class __bases__)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.addNextComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.addComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.getField (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.clone (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.getNextComponentIndex (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.getComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.getRecordPath (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta - **INHERITS** -> gui.battle_results.components.base.DictMeta (Runtime class __bases__)
- gui.battle_results.components.base.PropertyMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.PropertyMeta.bind (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.PropertyMeta.clone (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.PropertyMeta.generateComponents (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.PropertyMeta.replace (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.bind (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.clone (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.generateComponents (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.isComponentGenerated (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.getDefault (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.addMeta (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta - **DECLARES_METHOD** -> gui.battle_results.components.base.VOMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.getVO (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.addComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.getField (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.clear (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.getComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.getRecordPath (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.clone (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsComponent.setRecord (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **INHERITS** -> gui.battle_results.components.base.StatsComponent (Runtime class __bases__)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem.getVO (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem.addComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem.getField (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem.clone (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem.getComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem._convert (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem.getRecordPath (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem - **DECLARES_METHOD** -> gui.battle_results.components.base.StatsItem.setRecord (Runtime class dictionary)
- gui.battle_results.components.base - **IMPORTS** -> typing (Runtime module namespace reference)