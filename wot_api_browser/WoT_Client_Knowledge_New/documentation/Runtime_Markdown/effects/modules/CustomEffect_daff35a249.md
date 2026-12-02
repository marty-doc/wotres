# CustomEffect

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/CustomEffect
- **Objects:** 83
- **Updated:** 2026-12-02 10:56:48

## Objects

### CustomEffect

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/CustomEffect.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "CustomEffectsDescriptor", 
    "DiscreteSelectorDesc", 
    "EffectDescriptorBase", 
    "EffectListSelectorDesc", 
    "EffectNode", 
    "EffectSelectorDesc", 
    "EffectSettings", 
    "EffectsList", 
    "ExhaustEffectDescriptor", 
    "ExhaustMainSelector", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MainCustomSelector", 
    "MainSelectorBase", 
    "MatkindSelectorDesc", 
    "RangeSelectorDesc", 
    "RangeTable", 
    "SelectorDesc", 
    "SelectorDescFactory", 
    "SoftException", 
    "UnionSelectorDesc", 
    "_xml", 
    "absolute_import", 
    "gEffectLists", 
    "gNodes", 
    "getEffectList", 
    "intern", 
    "makeDescVariable", 
    "material_kinds", 
    "setEffectList", 
    "viewitems", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.CustomEffectsDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_CustomEffectsDescriptor__effects", 
    "create", 
    "destroy", 
    "effects", 
    "getActiveEffects", 
    "getDescriptor"
  ], 
  "bases": [
    "CustomEffect.EffectDescriptorBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.CustomEffectsDescriptor.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.CustomEffectsDescriptor.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.CustomEffectsDescriptor.effects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.CustomEffectsDescriptor.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects, args, resetEffectArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.CustomEffectsDescriptor.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dataSection, customDescriptors, xmlCtx, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.DiscreteSelectorDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_selectors", 
    "fillTemplate", 
    "getActiveEffects", 
    "read", 
    "selectors"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.DiscreteSelectorDesc.fillTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.DiscreteSelectorDesc.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.DiscreteSelectorDesc.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.DiscreteSelectorDesc.selectors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectDescriptorBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_selectorDesc", 
    "getActiveEffects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.EffectDescriptorBase.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects, args, resetEffectArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectDescriptorBase"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.EffectListSelectorDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "CustomEffect.EffectSelectorDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectNode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "EFFECT_ID", 
    "EFFECT_LIST", 
    "EFFECT_TTL", 
    "_EffectNode__drawOrder", 
    "_EffectNode__effects", 
    "_EffectNode__node", 
    "_EffectNode__nodeDefaultLocalTranslation", 
    "_EffectNode__nodeName", 
    "_EffectNode__remappedNode", 
    "_EffectNode__waterY", 
    "_PIXIE_ENABLED", 
    "_PIXIE_NAME", 
    "_PIXIE_REF", 
    "_PIXIE_TTL", 
    "correctWater", 
    "deactivate", 
    "destroy", 
    "enable", 
    "node", 
    "nodeName", 
    "remapNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.EffectNode.correctWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterShiftRel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectNode"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, XML and Game Configuration

### CustomEffect.EffectNode.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectNode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.EffectNode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectNode"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, XML and Game Configuration

### CustomEffect.EffectNode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectID, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectNode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.EffectNode.node

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.EffectNode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.EffectNode.nodeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.EffectNode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.EffectNode.remapNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromNode, toNode, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectNode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.EffectSelectorDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_EffectSelectorDesc__hardPoint", 
    "_EffectSelectorDesc__makeId", 
    "_EffectSelectorDesc__makeIdWithHP", 
    "_EffectSelectorDesc__ttl", 
    "_effectList", 
    "_id", 
    "fillTemplate", 
    "getActiveEffects", 
    "isEffectList", 
    "read"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeIdWithHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectSelectorDesc.fillTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectSelectorDesc.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectSelectorDesc.isEffectList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectSelectorDesc.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.EffectSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "SETTINGS_NO", 
    "SETTING_DUST", 
    "SETTING_EXHAUST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### CustomEffect.ExhaustEffectDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ExhaustEffectDescriptor__descriptors", 
    "create", 
    "descriptors", 
    "getActiveEffects", 
    "nodes"
  ], 
  "bases": [
    "CustomEffect.EffectDescriptorBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.ExhaustEffectDescriptor.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.ExhaustEffectDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.ExhaustEffectDescriptor.descriptors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CustomEffect.ExhaustEffectDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.ExhaustEffectDescriptor.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects, args, resetEffectArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.ExhaustEffectDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### CustomEffect.ExhaustMainSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExhaustMainSelector__createEffects", 
    "enable", 
    "settingsFlags"
  ], 
  "bases": [
    "CustomEffect.MainSelectorBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.ExhaustMainSelector._ExhaustMainSelector__createEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects, args, nodes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.ExhaustMainSelector"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.ExhaustMainSelector.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectID, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.ExhaustMainSelector"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.ExhaustMainSelector.settingsFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.ExhaustMainSelector"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### CustomEffect.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### CustomEffect.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainCustomSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MainCustomSelector__createEffects", 
    "enable", 
    "settingsFlags"
  ], 
  "bases": [
    "CustomEffect.MainSelectorBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainCustomSelector._MainCustomSelector__createEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainCustomSelector"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainCustomSelector.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectID, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainCustomSelector"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainCustomSelector.settingsFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainCustomSelector"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### CustomEffect.MainSelectorBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MainSelectorBase__resetEffects", 
    "destroy", 
    "effectNodes", 
    "enable", 
    "settingsFlags", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainSelectorBase._MainSelectorBase__resetEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetEffectArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainSelectorBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### CustomEffect.MainSelectorBase.effectNodes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.MainSelectorBase.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectID, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainSelectorBase.settingsFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### CustomEffect.MainSelectorBase.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainSelectorBase.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MainSelectorBase.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args, effectsToReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MainSelectorBase"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MatkindSelectorDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "read"
  ], 
  "bases": [
    "CustomEffect.DiscreteSelectorDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.MatkindSelectorDesc.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.MatkindSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.RangeSelectorDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_RangeSelectorDesc__keys", 
    "_selectors", 
    "fillTemplate", 
    "getActiveEffects", 
    "read"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.RangeSelectorDesc.fillTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.RangeSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.RangeSelectorDesc.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.RangeSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.RangeSelectorDesc.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.RangeSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.RangeTable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "lookup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.RangeTable.lookup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.RangeTable"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_isPC", 
    "_variable", 
    "fillTemplate", 
    "getActiveEffects", 
    "read"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDesc.fillTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDesc.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDesc.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDescFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "initFactory", 
    "readEffectLists", 
    "readNodes", 
    "releseFactory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDescFactory.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDescFactory.initFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDescFactory.readEffectLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SelectorDescFactory.readNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffect.SelectorDescFactory.releseFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### CustomEffect.UnionSelectorDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_selectors", 
    "fillTemplate", 
    "getActiveEffects", 
    "read"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.UnionSelectorDesc.fillTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.UnionSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.UnionSelectorDesc.getActiveEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.UnionSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.UnionSelectorDesc.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffect.UnionSelectorDesc"
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.getEffectList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### CustomEffect.makeDescVariable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (templateVar, args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.setEffectList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### CustomEffect.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### CustomEffect.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- CustomEffect.RangeSelectorDesc - **INHERITS** -> CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.RangeSelectorDesc - **DECLARES_METHOD** -> CustomEffect.RangeSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.RangeSelectorDesc - **DECLARES_METHOD** -> CustomEffect.RangeSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.RangeSelectorDesc - **DECLARES_METHOD** -> CustomEffect.RangeSelectorDesc.read (Runtime class dictionary)
- CustomEffect.SelectorDescFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect.SelectorDescFactory - **DECLARES_METHOD** -> CustomEffect.SelectorDescFactory.readEffectLists (Runtime class dictionary)
- CustomEffect.SelectorDescFactory - **DECLARES_METHOD** -> CustomEffect.SelectorDescFactory.initFactory (Runtime class dictionary)
- CustomEffect.SelectorDescFactory - **DECLARES_METHOD** -> CustomEffect.SelectorDescFactory.create (Runtime class dictionary)
- CustomEffect.SelectorDescFactory - **DECLARES_METHOD** -> CustomEffect.SelectorDescFactory.readNodes (Runtime class dictionary)
- CustomEffect.SelectorDescFactory - **DECLARES_METHOD** -> CustomEffect.SelectorDescFactory.releseFactory (Runtime class dictionary)
- CustomEffect.EffectDescriptorBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect.EffectDescriptorBase - **DECLARES_METHOD** -> CustomEffect.EffectDescriptorBase.getActiveEffects (Runtime class dictionary)
- CustomEffect.EffectNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect.EffectNode - **DECLARES_PROPERTY** -> CustomEffect.EffectNode.node (Runtime property descriptor)
- CustomEffect.EffectNode - **DECLARES_METHOD** -> CustomEffect.EffectNode.enable (Runtime class dictionary)
- CustomEffect.EffectNode - **DECLARES_PROPERTY** -> CustomEffect.EffectNode.nodeName (Runtime property descriptor)
- CustomEffect.EffectNode - **DECLARES_METHOD** -> CustomEffect.EffectNode.deactivate (Runtime class dictionary)
- CustomEffect.EffectNode - **DECLARES_METHOD** -> CustomEffect.EffectNode.correctWater (Runtime class dictionary)
- CustomEffect.EffectNode - **DECLARES_METHOD** -> CustomEffect.EffectNode.remapNode (Runtime class dictionary)
- CustomEffect.EffectNode - **DECLARES_METHOD** -> CustomEffect.EffectNode.destroy (Runtime class dictionary)
- CustomEffect.ExhaustEffectDescriptor - **INHERITS** -> CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- CustomEffect.ExhaustEffectDescriptor - **DECLARES_METHOD** -> CustomEffect.ExhaustEffectDescriptor.getActiveEffects (Runtime class dictionary)
- CustomEffect.ExhaustEffectDescriptor - **DECLARES_PROPERTY** -> CustomEffect.ExhaustEffectDescriptor.descriptors (Runtime property descriptor)
- CustomEffect.ExhaustEffectDescriptor - **DECLARES_METHOD** -> CustomEffect.ExhaustEffectDescriptor.create (Runtime class dictionary)
- CustomEffect.ExhaustMainSelector - **INHERITS** -> CustomEffect.MainSelectorBase (Runtime class __bases__)
- CustomEffect.ExhaustMainSelector - **DECLARES_METHOD** -> CustomEffect.ExhaustMainSelector.settingsFlags (Runtime class dictionary)
- CustomEffect.ExhaustMainSelector - **DECLARES_METHOD** -> CustomEffect.ExhaustMainSelector.enable (Runtime class dictionary)
- CustomEffect.ExhaustMainSelector - **DECLARES_METHOD** -> CustomEffect.ExhaustMainSelector._ExhaustMainSelector__createEffects (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc - **INHERITS** -> CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.EffectSelectorDesc - **DECLARES_METHOD** -> CustomEffect.EffectSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc - **DECLARES_METHOD** -> CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeId (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc - **DECLARES_METHOD** -> CustomEffect.EffectSelectorDesc.read (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc - **DECLARES_PROPERTY** -> CustomEffect.EffectSelectorDesc.isEffectList (Runtime property descriptor)
- CustomEffect.EffectSelectorDesc - **DECLARES_METHOD** -> CustomEffect.EffectSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc - **DECLARES_METHOD** -> CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeIdWithHP (Runtime class dictionary)
- CustomEffect.SelectorDesc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect.SelectorDesc - **DECLARES_METHOD** -> CustomEffect.SelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.SelectorDesc - **DECLARES_METHOD** -> CustomEffect.SelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.SelectorDesc - **DECLARES_METHOD** -> CustomEffect.SelectorDesc.read (Runtime class dictionary)
- CustomEffect.DiscreteSelectorDesc - **INHERITS** -> CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.DiscreteSelectorDesc - **DECLARES_METHOD** -> CustomEffect.DiscreteSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.DiscreteSelectorDesc - **DECLARES_METHOD** -> CustomEffect.DiscreteSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.DiscreteSelectorDesc - **DECLARES_METHOD** -> CustomEffect.DiscreteSelectorDesc.read (Runtime class dictionary)
- CustomEffect.DiscreteSelectorDesc - **DECLARES_PROPERTY** -> CustomEffect.DiscreteSelectorDesc.selectors (Runtime property descriptor)
- CustomEffect.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- CustomEffect.RangeTable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect.RangeTable - **DECLARES_METHOD** -> CustomEffect.RangeTable.lookup (Runtime class dictionary)
- CustomEffect.EffectSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect.UnionSelectorDesc - **INHERITS** -> CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.UnionSelectorDesc - **DECLARES_METHOD** -> CustomEffect.UnionSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.UnionSelectorDesc - **DECLARES_METHOD** -> CustomEffect.UnionSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.UnionSelectorDesc - **DECLARES_METHOD** -> CustomEffect.UnionSelectorDesc.read (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor - **INHERITS** -> CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- CustomEffect.CustomEffectsDescriptor - **DECLARES_METHOD** -> CustomEffect.CustomEffectsDescriptor.getDescriptor (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor - **DECLARES_METHOD** -> CustomEffect.CustomEffectsDescriptor.create (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor - **DECLARES_METHOD** -> CustomEffect.CustomEffectsDescriptor.getActiveEffects (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor - **DECLARES_PROPERTY** -> CustomEffect.CustomEffectsDescriptor.effects (Runtime property descriptor)
- CustomEffect.CustomEffectsDescriptor - **DECLARES_METHOD** -> CustomEffect.CustomEffectsDescriptor.destroy (Runtime class dictionary)
- CustomEffect.MatkindSelectorDesc - **INHERITS** -> CustomEffect.DiscreteSelectorDesc (Runtime class __bases__)
- CustomEffect.MatkindSelectorDesc - **DECLARES_METHOD** -> CustomEffect.MatkindSelectorDesc.read (Runtime class dictionary)
- CustomEffect - **IMPORTS** -> helpers.EffectsList (Runtime module namespace reference)
- CustomEffect - **IMPORTS** -> items._xml (Runtime module namespace reference)
- CustomEffect.EffectListSelectorDesc - **INHERITS** -> CustomEffect.EffectSelectorDesc (Runtime class __bases__)
- CustomEffect.MainCustomSelector - **INHERITS** -> CustomEffect.MainSelectorBase (Runtime class __bases__)
- CustomEffect.MainCustomSelector - **DECLARES_METHOD** -> CustomEffect.MainCustomSelector.settingsFlags (Runtime class dictionary)
- CustomEffect.MainCustomSelector - **DECLARES_METHOD** -> CustomEffect.MainCustomSelector.enable (Runtime class dictionary)
- CustomEffect.MainCustomSelector - **DECLARES_METHOD** -> CustomEffect.MainCustomSelector._MainCustomSelector__createEffects (Runtime class dictionary)
- CustomEffect.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- CustomEffect.MainSelectorBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffect.MainSelectorBase - **DECLARES_METHOD** -> CustomEffect.MainSelectorBase.settingsFlags (Runtime class dictionary)
- CustomEffect.MainSelectorBase - **DECLARES_METHOD** -> CustomEffect.MainSelectorBase.enable (Runtime class dictionary)
- CustomEffect.MainSelectorBase - **DECLARES_PROPERTY** -> CustomEffect.MainSelectorBase.effectNodes (Runtime property descriptor)
- CustomEffect.MainSelectorBase - **DECLARES_METHOD** -> CustomEffect.MainSelectorBase.stop (Runtime class dictionary)
- CustomEffect.MainSelectorBase - **DECLARES_METHOD** -> CustomEffect.MainSelectorBase.update (Runtime class dictionary)
- CustomEffect.MainSelectorBase - **DECLARES_METHOD** -> CustomEffect.MainSelectorBase.start (Runtime class dictionary)
- CustomEffect.MainSelectorBase - **DECLARES_METHOD** -> CustomEffect.MainSelectorBase._MainSelectorBase__resetEffects (Runtime class dictionary)
- CustomEffect.MainSelectorBase - **DECLARES_METHOD** -> CustomEffect.MainSelectorBase.destroy (Runtime class dictionary)