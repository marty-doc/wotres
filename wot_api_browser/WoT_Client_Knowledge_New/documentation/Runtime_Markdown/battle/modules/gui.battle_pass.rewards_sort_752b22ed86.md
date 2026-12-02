# gui.battle_pass.rewards_sort

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.rewards_sort
- **Objects:** 25
- **Updated:** 2026-12-02 11:04:24

## Objects

### gui.battle_pass.rewards_sort

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/rewards_sort.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "Enum", 
    "GUI_NATIONS", 
    "GUI_NATIONS_ORDER_INDEX", 
    "NONE_INDEX", 
    "_BASE_PATTERN", 
    "_Enum", 
    "_REWARDS_ORDER", 
    "_REWARDS_SORT_KEYS", 
    "_REWARDS_TYPES_ORDER", 
    "_REWARD_BATTLE_BOOSTER_EXTRACTOR", 
    "_REWARD_NAME_EXTRACTOR", 
    "_REWARD_NATION_EXTRACTOR", 
    "_Reward", 
    "_RewardType", 
    "_defaultItemSort", 
    "_extractRewardName", 
    "_extractRewardNation", 
    "_logger", 
    "_rewardSortByNation", 
    "_rewardSortByType", 
    "_rewardTypeSortKey", 
    "absolute_import", 
    "getItemsSortKey", 
    "getTypesSortKey", 
    "logging", 
    "partial", 
    "re", 
    "safeIndexOf", 
    "unique"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.rewards_sort.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.rewards_sort.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.NONE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._BASE_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(basic|enhanced|improved|trophy|modernized)*([a-z]+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._Enum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "makeValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.rewards_sort._Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._Enum.makeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.rewards_sort._Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._Reward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ADDITIONAL_INVISIBILITY_DEVICE", 
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIM_DRIVES", 
    "AIM_DRIVES_AIM_STABILIZER", 
    "AIM_STABILIZER", 
    "ANTI_FRAGMENTATION", 
    "BLUEPRINT", 
    "BROCHURE", 
    "CAMOUFLAGE", 
    "COMM_VIEW", 
    "CONFIGURATION", 
    "GROUSERS", 
    "GUIDE", 
    "HEALTH_RESERVE", 
    "HEALTH_RESERVE_ANTI_FRAGMENTATION", 
    "OPTICS", 
    "RADIO", 
    "RAMMER", 
    "ROT_MECHANISM", 
    "SIGHTS", 
    "SIGHTS_ENHANCED_AIM_DRIVES", 
    "STEREOSCOPE", 
    "TANK_RAMMER", 
    "TURBOCHARGER", 
    "TURBOCHARGER_ROT_MECHANISM", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "gui.battle_pass.rewards_sort._Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._Reward._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.rewards_sort._Reward"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._RewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BLUEPRINT", 
    "BROCHURE", 
    "CREW_BOOK", 
    "DEVICE", 
    "GUIDE", 
    "MODERNIZED_DEVICE", 
    "TROPHY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "gui.battle_pass.rewards_sort._Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.rewards_sort._RewardType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._defaultItemSort

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._extractRewardName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardRawName, extractor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._extractRewardNation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardRawName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Progression and Economy

### gui.battle_pass.rewards_sort._rewardSortByNation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._rewardSortByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardType, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort._rewardTypeSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.getItemsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.getTypesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.safeIndexOf

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.rewards_sort.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.battle_pass.rewards_sort._Reward - **INHERITS** -> gui.battle_pass.rewards_sort._Enum (Runtime class __bases__)
- gui.battle_pass.rewards_sort._Reward - **DECLARES_METHOD** -> gui.battle_pass.rewards_sort._Reward._member_type_ (Runtime class dictionary)
- gui.battle_pass.rewards_sort._RewardType - **INHERITS** -> gui.battle_pass.rewards_sort._Enum (Runtime class __bases__)
- gui.battle_pass.rewards_sort._RewardType - **DECLARES_METHOD** -> gui.battle_pass.rewards_sort._RewardType._member_type_ (Runtime class dictionary)
- gui.battle_pass.rewards_sort - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.rewards_sort - **IMPORTS** -> re (Runtime module namespace reference)
- gui.battle_pass.rewards_sort.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.rewards_sort.Enum - **DECLARES_METHOD** -> gui.battle_pass.rewards_sort.Enum._member_type_ (Runtime class dictionary)
- gui.battle_pass.rewards_sort.Enum - **DECLARES_METHOD** -> gui.battle_pass.rewards_sort.Enum._convert (Runtime class dictionary)
- gui.battle_pass.rewards_sort - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.rewards_sort._Enum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_pass.rewards_sort._Enum - **DECLARES_METHOD** -> gui.battle_pass.rewards_sort._Enum._member_type_ (Runtime class dictionary)
- gui.battle_pass.rewards_sort._Enum - **DECLARES_METHOD** -> gui.battle_pass.rewards_sort._Enum.makeValue (Runtime class dictionary)
- gui.battle_pass.rewards_sort.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)