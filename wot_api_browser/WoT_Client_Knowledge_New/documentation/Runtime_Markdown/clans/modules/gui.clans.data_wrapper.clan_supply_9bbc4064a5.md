# gui.clans.data_wrapper.clan_supply

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.data_wrapper.clan_supply
- **Objects:** 111
- **Updated:** 2026-12-02 11:04:49

## Objects

### gui.clans.data_wrapper.clan_supply

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/data_wrapper/clan_supply.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "CONDITIONS_TYPE", 
    "CONST_CONTAINER", 
    "CommonCondition", 
    "ConditionRuleType", 
    "ConditionSquadState", 
    "ConditionsInfo", 
    "DataNames", 
    "Dict", 
    "ExpCondition", 
    "FragsCondition", 
    "FullDamageCondition", 
    "List", 
    "NamedTuple", 
    "PointProgress", 
    "PointSettings", 
    "PointStatus", 
    "ProgressionProgress", 
    "ProgressionSettings", 
    "Quest", 
    "QuestStatus", 
    "QuestsInfo", 
    "SimpleCondition", 
    "TYPE_CHECKING", 
    "Union", 
    "WinCondition", 
    "_RULE_TYPE_TO_CLAZZ", 
    "_logger", 
    "_makeSimpleCondition", 
    "logging", 
    "makeQuestInfo", 
    "makeTupleByDict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONDITIONS_TYPE

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CommonCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonCondition(level_from, level_to)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "level_from", 
    "level_to"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CommonCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CommonCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CommonCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CommonCondition.level_from

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.CommonCondition.level_to

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.CommonCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionRuleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EXP", 
    "FRAGS", 
    "FULL_DAMAGE", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionSquadState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DETACHMENT", 
    "PLATOON", 
    "SOLO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ConditionsInfo(main, alternative, common)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "alternative", 
    "common", 
    "main"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionsInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionsInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ConditionsInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionsInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ConditionsInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionsInfo.alternative

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionsInfo.common

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ConditionsInfo.main

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ConditionsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.DataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.Dict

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ExpCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExpCondition(type, exp_earned)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "exp_earned", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ExpCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ExpCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExpCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ExpCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExpCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ExpCondition.exp_earned

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ExpCondition.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ExpCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FragsCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FragsCondition(type, frags_count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "frags_count", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FragsCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FragsCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FragsCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FragsCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FragsCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FragsCondition.frags_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FragsCondition.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FragsCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FullDamageCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FullDamageCondition(type, full_damage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "full_damage", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FullDamageCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FullDamageCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FullDamageCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FullDamageCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FullDamageCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FullDamageCondition.full_damage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.FullDamageCondition.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.FullDamageCondition"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.List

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.List"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.PointProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PointSettings(status,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.PointProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PointSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PointSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointProgress.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.PointSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PointSettings(is_elite, price, rewards)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "is_elite", 
    "price", 
    "rewards"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.PointSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PointSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PointSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointSettings.is_elite

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointSettings.price

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.data_wrapper.clan_supply.PointSettings.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.PointSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.PointStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "PURCHASED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.ProgressionProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ProgressionProgress(last_purchased, points)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "last_purchased", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.clans.data_wrapper.clan_supply.ProgressionProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.clans.data_wrapper.clan_supply.ProgressionProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ProgressionProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.clans.data_wrapper.clan_supply.ProgressionProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ProgressionProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.clans.data_wrapper.clan_supply.ProgressionProgress.last_purchased

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.clans.data_wrapper.clan_supply.ProgressionProgress.points

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.clans.data_wrapper.clan_supply.ProgressionSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ProgressionSettings(enabled, points)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.ProgressionSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.ProgressionSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ProgressionSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.ProgressionSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ProgressionSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.ProgressionSettings.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.ProgressionSettings.points

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.ProgressionSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.data_wrapper.clan_supply.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Quest(name, level, current_progress, required_progress, status, conditions, rewards)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditions", 
    "current_progress", 
    "level", 
    "name", 
    "required_progress", 
    "rewards", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.clans.data_wrapper.clan_supply.Quest._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Quest object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Quest object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest.current_progress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest.required_progress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.Quest.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.clans.data_wrapper.clan_supply.Quest.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

QuestsInfo(enabled, cycle_end, cycle_duration, previous_rewards, quests)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "cycle_duration", 
    "cycle_end", 
    "enabled", 
    "previous_rewards", 
    "quests"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.clans.data_wrapper.clan_supply.QuestsInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestsInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new QuestsInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestsInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new QuestsInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_end

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestsInfo.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.QuestsInfo.previous_rewards

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.clans.data_wrapper.clan_supply.QuestsInfo.quests

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.QuestsInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.SimpleCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SimpleCondition(rule, squad_states)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "rule", 
    "squad_states"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.SimpleCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.SimpleCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SimpleCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.SimpleCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SimpleCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.SimpleCondition.rule

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.SimpleCondition.squad_states

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.SimpleCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.WinCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WinCondition(type,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.WinCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.WinCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WinCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.WinCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WinCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.WinCondition.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.clan_supply.WinCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.data_wrapper.clan_supply._makeSimpleCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditionData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.clan_supply.makeQuestInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (incomeData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.data_wrapper.clan_supply.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.data_wrapper.clan_supply.FullDamageCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.FullDamageCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.FullDamageCondition.full_damage (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.FullDamageCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.FullDamageCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FullDamageCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.FullDamageCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.WinCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.WinCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.WinCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.WinCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.WinCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.WinCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.WinCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.WinCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.WinCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.List - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.List._gorg (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FragsCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.FragsCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.FragsCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FragsCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.FragsCondition.frags_count (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.FragsCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.FragsCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FragsCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.FragsCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.FragsCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.FragsCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ConditionsInfo._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ConditionsInfo._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ConditionsInfo._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ConditionsInfo.alternative (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ConditionsInfo.main (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ConditionsInfo.common (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.clans.data_wrapper.clan_supply.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.Dict - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.Dict._gorg (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.QuestsInfo._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.QuestsInfo._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.QuestsInfo.previous_rewards (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.QuestsInfo._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_end (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.QuestsInfo.enabled (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.QuestsInfo.cycle_duration (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.QuestsInfo - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.QuestsInfo.quests (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.PointProgress - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.PointProgress.status (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointProgress - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.PointProgress._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointProgress - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.PointProgress._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointProgress - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.PointProgress._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CommonCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.CommonCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CommonCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CommonCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CommonCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CommonCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.CommonCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.CommonCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.CommonCondition.level_from (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.CommonCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.CommonCondition.level_to (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionRuleType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ProgressionProgress.last_purchased (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ProgressionProgress._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ProgressionProgress._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ProgressionProgress.points (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionProgress - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ProgressionProgress._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ProgressionSettings._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ProgressionSettings.enabled (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ProgressionSettings._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ProgressionSettings.points (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ProgressionSettings - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ProgressionSettings._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.DataNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.Quest - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.Quest.status (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.Quest.rewards (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.Quest._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.Quest.current_progress (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.Quest._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.Quest._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.Quest.name (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.Quest.level (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.Quest.conditions (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.Quest - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.Quest.required_progress (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ExpCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.ExpCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ExpCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ExpCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ExpCondition.exp_earned (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ExpCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ExpCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ExpCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.ExpCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.ExpCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.ExpCondition.type (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.ConditionSquadState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.SimpleCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.SimpleCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.SimpleCondition.squad_states (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.SimpleCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.SimpleCondition._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.SimpleCondition - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.SimpleCondition.rule (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.SimpleCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.SimpleCondition._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.SimpleCondition - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.SimpleCondition._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.clan_supply.PointSettings - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.PointSettings.is_elite (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointSettings - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.PointSettings._make (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointSettings - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.PointSettings.price (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointSettings - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.PointSettings._replace (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.PointSettings - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.clan_supply.PointSettings.rewards (Runtime property descriptor)
- gui.clans.data_wrapper.clan_supply.PointSettings - **DECLARES_METHOD** -> gui.clans.data_wrapper.clan_supply.PointSettings._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.clan_supply.QuestStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)