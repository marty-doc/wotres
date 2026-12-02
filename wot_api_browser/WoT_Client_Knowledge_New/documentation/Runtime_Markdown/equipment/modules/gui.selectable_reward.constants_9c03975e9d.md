# gui.selectable_reward.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.selectable_reward.constants
- **Objects:** 10
- **Updated:** 2026-12-02 11:15:59

## Objects

### gui.selectable_reward.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/selectable_reward/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "EPIC_OFFER_TOKEN_PREFIX", 
    "Enum", 
    "FEATURE_TO_PREFIX", 
    "Features", 
    "SELECTABLE_BONUS_NAME", 
    "YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.constants.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.constants.EPIC_OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:epic:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.constants.Enum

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

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.constants.Enum"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.constants.Enum"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.constants.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EPIC", 
    "RANKED", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.constants.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.constants.Features"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.constants.SELECTABLE_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectableBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.constants.YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:ranked_battles:deluxe

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.selectable_reward.constants.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.selectable_reward.constants.Features - **DECLARES_METHOD** -> gui.selectable_reward.constants.Features._member_type_ (Runtime class dictionary)
- gui.selectable_reward.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.constants.Enum - **DECLARES_METHOD** -> gui.selectable_reward.constants.Enum._member_type_ (Runtime class dictionary)
- gui.selectable_reward.constants.Enum - **DECLARES_METHOD** -> gui.selectable_reward.constants.Enum._convert (Runtime class dictionary)