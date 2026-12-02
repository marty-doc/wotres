# holiday_ops_common.configs.resource_collecting_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/holiday_ops_common.configs.resource_collecting_config
- **Objects:** 21
- **Updated:** 2026-12-02 11:19:57

## Objects

### holiday_ops_common.configs.resource_collecting_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/configs/resource_collecting_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CollectingDescriptor", 
    "Dict", 
    "List", 
    "Optional", 
    "ResourceCollectingConfig", 
    "ResourceCollectingConsts", 
    "Union", 
    "absolute_import", 
    "lmap"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCollectingCooldown", 
    "getID", 
    "getResources", 
    "getSkippedDaysAmount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getCollectingCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skippedDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getSkippedDaysAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastCollectingDay, currentDay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.configs.resource_collecting_config.Dict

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

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.Dict"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.List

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

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.List"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCollectingDescriptorByIndex", 
    "getCollectingDescriptors", 
    "getCollectingNotifyTimeout", 
    "getFriendResources", 
    "getNextCollectingDescriptor", 
    "getNoFriendsNotifyTimeout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptorByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingNotifyTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNextCollectingDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNoFriendsNotifyTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication, Timers and Scheduling

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COLLECTINGS", 
    "COLLECTING_ID", 
    "CONFIG_NAME", 
    "COOLDOWN", 
    "FRIEND_RESOURCES", 
    "NOTIFY_NO_FRIENDS_TIMEOUT", 
    "NOTIFY_TIMEOUT", 
    "RESOURCES", 
    "RESOURCES_COLLECTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_common.configs.resource_collecting_config.lmap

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Maps and Environment

## Relationships

- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getSkippedDaysAmount (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getCollectingCooldown (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getID (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getResources (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.List - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.List._gorg (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNoFriendsNotifyTimeout (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingNotifyTimeout (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNextCollectingDescriptor (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptorByIndex (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getFriendResources (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptors (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.Dict - **DECLARES_METHOD** -> holiday_ops_common.configs.resource_collecting_config.Dict._gorg (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)