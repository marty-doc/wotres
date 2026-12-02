# frontline_common.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline_common.constants
- **Objects:** 3
- **Updated:** 2026-12-02 10:59:18

## Objects

### frontline_common.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/common/frontline_common/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettingsKeys", 
    "CallbackDataNames", 
    "absolute_import"
  ]
}

### frontline_common.constants.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "EVENT_KEY", 
    "RENT_BANNER_CLICKED", 
    "REWARD_TOKENS_RECEIVED", 
    "SKILL_POINTS_SHOWN", 
    "WELCOME_SCREEN_VIEWED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_common.constants.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FL_MODIFIER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers

## Relationships

- frontline_common.constants.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline_common.constants.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)