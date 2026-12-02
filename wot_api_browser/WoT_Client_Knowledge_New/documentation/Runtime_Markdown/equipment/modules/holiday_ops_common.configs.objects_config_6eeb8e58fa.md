# holiday_ops_common.configs.objects_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.configs.objects_config
- **Objects:** 18
- **Updated:** 2026-12-02 11:19:57

## Objects

### holiday_ops_common.configs.objects_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Dict", 
    "List", 
    "ObjectDescriptor", 
    "ObjectLevelDescriptor", 
    "ObjectsConfig", 
    "ObjectsConsts", 
    "Optional", 
    "absolute_import", 
    "lmap"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.Dict"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.List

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

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.List"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.ObjectDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getLevels", 
    "getNextLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectDescriptor.getLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectDescriptor"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectDescriptor.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectDescriptor"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getLevelID", 
    "getLevelPoints", 
    "getLevelPrice", 
    "getLevelToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectLevelDescriptor"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.configs.objects_config.ObjectsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getObjectByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.ObjectsConfig.getObjectByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.objects_config.ObjectsConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.ObjectsConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "OBJECTS", 
    "OBJECT_LEVELS", 
    "OBJECT_LEVEL_ID", 
    "OBJECT_LEVEL_POINTS", 
    "OBJECT_LEVEL_PRICE", 
    "OBJECT_LEVEL_TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.objects_config.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment, Resources and Configuration

## Relationships

- holiday_ops_common.configs.objects_config.ObjectsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectsConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.ObjectsConfig.getObjectByID (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.List - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.List._gorg (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectsConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.ObjectDescriptor.getNextLevel (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.ObjectDescriptor.getLevels (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.Dict - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.Dict._gorg (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelToken (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPoints (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelPrice (Runtime class dictionary)
- holiday_ops_common.configs.objects_config.ObjectLevelDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.objects_config.ObjectLevelDescriptor.getLevelID (Runtime class dictionary)