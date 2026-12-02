# uilogging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging
- **Objects:** 2
- **Updated:** 2026-12-02 11:23:11

## Objects

### uilogging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "absolute_import", 
    "advanced_achievement", 
    "base", 
    "clan_supply", 
    "constants", 
    "core", 
    "customization_3d_objects", 
    "dog_tags", 
    "easy_tank_equip", 
    "getUILoggingConfig", 
    "helpers", 
    "limited_ui", 
    "mods_statistic", 
    "newbie_hints", 
    "performance", 
    "player_satisfaction_rating", 
    "prebattle_highlights", 
    "seniority_awards", 
    "shop", 
    "vehicle_mechanics", 
    "wot_plus"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.getUILoggingConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

## Relationships

- uilogging - **IMPORTS** -> uilogging.player_satisfaction_rating (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.shop (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.newbie_hints (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.core (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.advanced_achievement (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.base (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.mods_statistic (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.seniority_awards (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.dog_tags (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.limited_ui (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.prebattle_highlights (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.wot_plus (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.customization_3d_objects (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.clan_supply (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.easy_tank_equip (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.helpers (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.constants (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.performance (Runtime module namespace reference)
- uilogging - **IMPORTS** -> uilogging.vehicle_mechanics (Runtime module namespace reference)