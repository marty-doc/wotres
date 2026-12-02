# resource_well.helpers.server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/resource_well.helpers.server_settings
- **Objects:** 41
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.helpers.server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/helpers/server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "List", 
    "ResourceWellConfig", 
    "RewardConfig", 
    "Tuple", 
    "_ResourceConfig", 
    "_logger", 
    "absolute_import", 
    "iteritems", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "str"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.List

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.List"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.ResourceWellConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ResourceWellConfig__packRewardsConfigs", 
    "defaults", 
    "getParentRewardID", 
    "getRewardConfig", 
    "getSortedRewardsByOrder", 
    "replace"
  ], 
  "bases": [
    "resource_well.helpers.server_settings._ResourceWellConfig"
  ]
}

### resource_well.helpers.server_settings.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.getParentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.getRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.getSortedRewardsByOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.RewardConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RewardConfig__packResourceConfigs", 
    "defaults"
  ], 
  "bases": [
    "resource_well.helpers.server_settings.RewardConfig"
  ]
}

### resource_well.helpers.server_settings.RewardConfig._RewardConfig__packResourceConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.RewardConfig"
}

### resource_well.helpers.server_settings.RewardConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.RewardConfig"
}

### resource_well.helpers.server_settings.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.Tuple"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings._ResourceConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "resource_well.helpers.server_settings._ResourceConfig"
  ]
}

### resource_well.helpers.server_settings._ResourceConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings._ResourceConfig"
}

### resource_well.helpers.server_settings._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics, XML and Game Configuration

### resource_well.helpers.server_settings.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### resource_well.helpers.server_settings.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.helpers.server_settings.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

## Relationships

- resource_well.helpers.server_settings - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.helpers.server_settings.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- resource_well.helpers.server_settings.Tuple - **DECLARES_METHOD** -> resource_well.helpers.server_settings.Tuple._gorg (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig - **INHERITS** -> resource_well.helpers.server_settings._ResourceWellConfig (Runtime class __bases__)
- resource_well.helpers.server_settings.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.ResourceWellConfig.getSortedRewardsByOrder (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.ResourceWellConfig.getRewardConfig (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.ResourceWellConfig.replace (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.ResourceWellConfig.defaults (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.ResourceWellConfig.getParentRewardID (Runtime class dictionary)
- resource_well.helpers.server_settings.RewardConfig - **INHERITS** -> resource_well.helpers.server_settings.RewardConfig (Runtime class __bases__)
- resource_well.helpers.server_settings.RewardConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.RewardConfig._RewardConfig__packResourceConfigs (Runtime class dictionary)
- resource_well.helpers.server_settings.RewardConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings.RewardConfig.defaults (Runtime class dictionary)
- resource_well.helpers.server_settings.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- resource_well.helpers.server_settings.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- resource_well.helpers.server_settings.List - **DECLARES_METHOD** -> resource_well.helpers.server_settings.List._gorg (Runtime class dictionary)
- resource_well.helpers.server_settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.helpers.server_settings.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.rpartition (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.endswith (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.splitlines (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.find (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.index (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.isprintable (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.format_map (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.rsplit (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.decode (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.split (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.encode (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.translate (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.startswith (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.replace (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.join (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.partition (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.rfind (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.maketrans (Runtime class dictionary)
- resource_well.helpers.server_settings.str - **DECLARES_METHOD** -> resource_well.helpers.server_settings.str.isidentifier (Runtime class dictionary)
- resource_well.helpers.server_settings._ResourceConfig - **INHERITS** -> resource_well.helpers.server_settings._ResourceConfig (Runtime class __bases__)
- resource_well.helpers.server_settings._ResourceConfig - **DECLARES_METHOD** -> resource_well.helpers.server_settings._ResourceConfig.defaults (Runtime class dictionary)