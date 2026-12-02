# achievements20.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/achievements20.settings
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:17

## Objects

### achievements20.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/achievements20/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Achievements20GeneralConst", 
    "AdvancedAchievementsConst"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### achievements20.settings.Achievements20GeneralConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALLOWED_SECTIONS", 
    "AUTO_GENERATING_RULES", 
    "EXTRA_SECTIONS", 
    "IS_LAYOUT_ENABLED", 
    "IS_LOG_SETTING_LAYOUT_ENABLED", 
    "IS_SUMMARY_ENABLED", 
    "IS_WTR_ENABLED", 
    "LAYOUT", 
    "LAYOUT_LENGTH", 
    "MAIN_SECTIONS", 
    "MANUAL_RULES", 
    "REQUIRED_COUNT_OF_BATTLES", 
    "WTR_STAGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### achievements20.settings.AdvancedAchievementsConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CUSTOMIZATION_ACHIEVEMENTS_ENABLED", 
    "ENABLED", 
    "EXCLUDED_CUSTOMIZATIONS", 
    "EXCLUDED_VEHICLES", 
    "VEHICLE_ACHIEVEMENTS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

## Relationships

- achievements20.settings.Achievements20GeneralConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.settings.AdvancedAchievementsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)