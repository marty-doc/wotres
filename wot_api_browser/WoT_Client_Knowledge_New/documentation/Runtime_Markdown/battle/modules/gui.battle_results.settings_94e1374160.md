# gui.battle_results.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.settings
- **Objects:** 9
- **Updated:** 2026-12-02 11:04:42

## Objects

### gui.battle_results.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_RESULTS_RECORD", 
    "CurrenciesConstants", 
    "EMBLEM_TYPE", 
    "FACTOR_VALUE", 
    "PLAYER_TEAM_RESULT", 
    "PREMIUM_STATE", 
    "PROGRESS_ACTION", 
    "UI_VISIBILITY"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.settings.BATTLE_RESULTS_RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.settings.CurrenciesConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "MULTY_FREE_XP", 
    "MULTY_XP", 
    "TMEN_XP", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.settings.EMBLEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CLAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.settings.FACTOR_VALUE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADDITIONAL_BONUS_ONE_FACTOR", 
    "ADDITIONAL_BONUS_ZERO_FACTOR", 
    "BASE_CREDITS_FACTOR", 
    "BASE_TMEN_XP_FACTOR", 
    "BASE_XP_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.settings.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.settings.PREMIUM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BOUGHT", 
    "BUY_ENABLED", 
    "HAS_ALREADY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### gui.battle_results.settings.PROGRESS_ACTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NEW_FREE_SKILL_UNLOCK_TYPE", 
    "NEW_SKILL_UNLOCK_TYPE", 
    "PURCHASE_UNLOCK_TYPE", 
    "RESEARCH_UNLOCK_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.battle_results.settings.UI_VISIBILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SHOW_RESOURCES", 
    "SHOW_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.battle_results.settings.FACTOR_VALUE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.UI_VISIBILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.PROGRESS_ACTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.PREMIUM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.BATTLE_RESULTS_RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.EMBLEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.settings.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)