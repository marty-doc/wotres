# persistent_data_cache_common.cached_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common.cached_data
- **Objects:** 32
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache_common.cached_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/cached_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CreatedData", 
    "LoadedData", 
    "MeasureExecutionTime", 
    "OrderedDict", 
    "absolute_import", 
    "dumps", 
    "getLogger", 
    "iteritems", 
    "listitems", 
    "loads", 
    "typing", 
    "wg_pickle"
  ]
}

### persistent_data_cache_common.cached_data.CreatedData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_data", 
    "_logger", 
    "_version", 
    "add", 
    "isEmpty", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.cached_data.CreatedData.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, provider, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.CreatedData"
}

### persistent_data_cache_common.cached_data.CreatedData.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.CreatedData"
}

### persistent_data_cache_common.cached_data.CreatedData.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.CreatedData"
}

### persistent_data_cache_common.cached_data.LoadedData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_data", 
    "_logger", 
    "_version", 
    "deserialize", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.cached_data.LoadedData.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.LoadedData"
}

### persistent_data_cache_common.cached_data.LoadedData.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.cached_data.LoadedData"
}

### persistent_data_cache_common.cached_data.MeasureExecutionTime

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

### persistent_data_cache_common.cached_data.MeasureExecutionTime._createMetricName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.MeasureExecutionTime"
}

**Additional Topics:** Statistics and Analytics

### persistent_data_cache_common.cached_data.MeasureExecutionTime.printTotalTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.MeasureExecutionTime"
}

### persistent_data_cache_common.cached_data.MeasureExecutionTime.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.MeasureExecutionTime"
}

### persistent_data_cache_common.cached_data.OrderedDict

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

### persistent_data_cache_common.cached_data.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict"
}

### persistent_data_cache_common.cached_data.dumps

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cachedData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.cached_data.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.cached_data.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.cached_data.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.cached_data.loads

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- persistent_data_cache_common.cached_data.MeasureExecutionTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.cached_data.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.cached_data.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.cached_data.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- persistent_data_cache_common.cached_data.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.keys (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.iteritems (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.update (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.pop (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.move_to_end (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.popitem (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.copy (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.iterkeys (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.fromkeys (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.setdefault (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.items (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.clear (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.values (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.OrderedDict.itervalues (Runtime class dictionary)
- persistent_data_cache_common.cached_data.CreatedData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.cached_data.CreatedData - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.CreatedData.isEmpty (Runtime class dictionary)
- persistent_data_cache_common.cached_data.CreatedData - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.CreatedData.toDict (Runtime class dictionary)
- persistent_data_cache_common.cached_data.CreatedData - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.CreatedData.add (Runtime class dictionary)
- persistent_data_cache_common.cached_data.LoadedData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.cached_data.LoadedData - **DECLARES_PROPERTY** -> persistent_data_cache_common.cached_data.LoadedData.version (Runtime property descriptor)
- persistent_data_cache_common.cached_data.LoadedData - **DECLARES_METHOD** -> persistent_data_cache_common.cached_data.LoadedData.deserialize (Runtime class dictionary)
- persistent_data_cache_common.cached_data - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache_common.cached_data - **IMPORTS** -> wg_pickle (Runtime module namespace reference)