# gui.shared.items_parameters.base_params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.base_params
- **Objects:** 29
- **Updated:** 2026-12-02 11:17:01

## Objects

### gui.shared.items_parameters.base_params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/base_params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CompatibleParams", 
    "GUI_SETTINGS", 
    "ParameterBase", 
    "ParamsDictProxy", 
    "WeightedParam", 
    "absolute_import", 
    "defaultdict", 
    "formatCompatibles", 
    "g_paramsCache", 
    "getInstalledModuleVehicle", 
    "inspect", 
    "iteritems", 
    "itervalues"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.CompatibleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCompatible", 
    "compatibles"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.CompatibleParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.CompatibleParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.CompatibleParams.compatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.base_params.CompatibleParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.items_parameters.base_params.ParameterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_extractRawParams", 
    "_getCompatible", 
    "_getPrecachedInfo", 
    "_getRawParams", 
    "getAllDataDict", 
    "getParamsDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParameterBase._extractRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParameterBase._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParameterBase._getPrecachedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParameterBase._getRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParameterBase.getAllDataDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParameterBase.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ParamsDictProxy__allAreLoaded", 
    "_ParamsDictProxy__cachedParams", 
    "_ParamsDictProxy__checkConditions", 
    "_ParamsDictProxy__conditions", 
    "_ParamsDictProxy__filteredByConditions", 
    "_ParamsDictProxy__loadAllValues", 
    "_ParamsDictProxy__paramsCalculator", 
    "_ParamsDictProxy__popped", 
    "get", 
    "items", 
    "iteritems", 
    "keys", 
    "pop", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.ParamsDictProxy.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.WeightedParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "weight"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.WeightedParam.weight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.base_params.WeightedParam"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.defaultdict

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_parameters.base_params.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.base_params.defaultdict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.formatCompatibles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, collection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.getInstalledModuleVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, itemDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.base_params.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.base_params.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.base_params.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.base_params.defaultdict - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.defaultdict.copy (Runtime class dictionary)
- gui.shared.items_parameters.base_params.WeightedParam - **INHERITS** -> gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.base_params.WeightedParam - **DECLARES_PROPERTY** -> gui.shared.items_parameters.base_params.WeightedParam.weight (Runtime property descriptor)
- gui.shared.items_parameters.base_params.ParameterBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.base_params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParameterBase._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParameterBase._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParameterBase.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParameterBase.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParameterBase._getRawParams (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParameterBase._getPrecachedInfo (Runtime class dictionary)
- gui.shared.items_parameters.base_params - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.shared.items_parameters.base_params - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.base_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.base_params.CompatibleParams - **INHERITS** -> gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.base_params.CompatibleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.base_params.CompatibleParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.base_params.CompatibleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.base_params.CompatibleParams.compatibles (Runtime property descriptor)