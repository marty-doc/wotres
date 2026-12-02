# persistent_data_cache_common.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common.manager
- **Objects:** 43
- **Updated:** 2026-12-02 11:22:27

## Objects

### persistent_data_cache_common.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_SAVING_TIMEOUT", 
    "DefaultPDCManager", 
    "ForceCreatingPDCManager", 
    "MeasureExecutionTime", 
    "OrderedDict", 
    "PDProvider", 
    "SoftException", 
    "absolute_import", 
    "getLogger", 
    "itervalues", 
    "typing", 
    "wg_async"
  ]
}

### persistent_data_cache_common.manager.DEFAULT_SAVING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### persistent_data_cache_common.manager.DefaultPDCManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_cache", 
    "_dataCreateTiming", 
    "_dataProviders", 
    "_loadData", 
    "_logger", 
    "_register", 
    "_start", 
    "_started", 
    "fini", 
    "load", 
    "save", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.manager.DefaultPDCManager._loadData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager._register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, factory, serializer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, factory, serializer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.DefaultPDCManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.DefaultPDCManager"
}

### persistent_data_cache_common.manager.ForceCreatingPDCManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_loadData"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.DefaultPDCManager"
  ]
}

### persistent_data_cache_common.manager.ForceCreatingPDCManager._loadData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.ForceCreatingPDCManager"
}

### persistent_data_cache_common.manager.MeasureExecutionTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createMetricName", 
    "_logger", 
    "_metricName", 
    "_totalTime", 
    "printTotalTime", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.manager.MeasureExecutionTime._createMetricName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.MeasureExecutionTime"
}

**Additional Topics:** Statistics and Analytics

### persistent_data_cache_common.manager.MeasureExecutionTime.printTotalTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.MeasureExecutionTime"
}

### persistent_data_cache_common.manager.MeasureExecutionTime.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.MeasureExecutionTime"
}

### persistent_data_cache_common.manager.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### persistent_data_cache_common.manager.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.OrderedDict"
}

### persistent_data_cache_common.manager.PDProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_data", 
    "_factory", 
    "_logger", 
    "_name", 
    "_serializer", 
    "create", 
    "deserialize", 
    "destroy", 
    "get", 
    "getSerializerClass", 
    "isDataCreated", 
    "name", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.manager.PDProvider.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

**Additional Topics:** Damage and Destruction

### persistent_data_cache_common.manager.PDProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.getSerializerClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.isDataCreated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.PDProvider.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.manager.PDProvider"
}

### persistent_data_cache_common.manager.SoftException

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

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.manager.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.manager.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- persistent_data_cache_common.manager.MeasureExecutionTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.manager.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.manager.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.manager.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.manager.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.manager.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.manager.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- persistent_data_cache_common.manager.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.keys (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.iteritems (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.update (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.pop (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.move_to_end (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.popitem (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.copy (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.iterkeys (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.fromkeys (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.setdefault (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.items (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.clear (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.values (Runtime class dictionary)
- persistent_data_cache_common.manager.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.manager.OrderedDict.itervalues (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_PROPERTY** -> persistent_data_cache_common.manager.PDProvider.name (Runtime property descriptor)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.manager.PDProvider.deserialize (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.manager.PDProvider.get (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.manager.PDProvider.create (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.manager.PDProvider.serialize (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_PROPERTY** -> persistent_data_cache_common.manager.PDProvider.isDataCreated (Runtime property descriptor)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.manager.PDProvider.destroy (Runtime class dictionary)
- persistent_data_cache_common.manager.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.manager.PDProvider.getSerializerClass (Runtime class dictionary)
- persistent_data_cache_common.manager - **IMPORTS** -> wg_async (Runtime module namespace reference)
- persistent_data_cache_common.manager.ForceCreatingPDCManager - **INHERITS** -> persistent_data_cache_common.manager.DefaultPDCManager (Runtime class __bases__)
- persistent_data_cache_common.manager.ForceCreatingPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.ForceCreatingPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.manager.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.DefaultPDCManager.load (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.DefaultPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.DefaultPDCManager.save (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.DefaultPDCManager._register (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.DefaultPDCManager.fini (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.DefaultPDCManager.start (Runtime class dictionary)
- persistent_data_cache_common.manager.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.manager.DefaultPDCManager._start (Runtime class dictionary)
- persistent_data_cache_common.manager - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache_common.manager.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)