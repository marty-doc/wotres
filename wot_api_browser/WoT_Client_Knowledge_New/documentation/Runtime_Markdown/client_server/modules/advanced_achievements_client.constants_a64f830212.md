# advanced_achievements_client.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/advanced_achievements_client.constants
- **Objects:** 8
- **Updated:** 2026-12-02 10:57:17

## Objects

### advanced_achievements_client.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/advanced_achievements_client/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AchievementType", 
    "BONUS_PRIORITY_MAP", 
    "Enum", 
    "NEAREST_REQUIRED_COUNT", 
    "TROPHIES_ACHIEVEMENT_ID", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.constants.AchievementType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CUMULATIVE", 
    "REGULAR", 
    "STEPPED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.constants.AchievementType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.constants.AchievementType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.constants.Enum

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.constants.Enum"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.constants.Enum"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.constants.NEAREST_REQUIRED_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.constants.TROPHIES_ACHIEVEMENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- advanced_achievements_client.constants.AchievementType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advanced_achievements_client.constants.AchievementType - **DECLARES_METHOD** -> advanced_achievements_client.constants.AchievementType._member_type_ (Runtime class dictionary)
- advanced_achievements_client.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.constants.Enum - **DECLARES_METHOD** -> advanced_achievements_client.constants.Enum._member_type_ (Runtime class dictionary)
- advanced_achievements_client.constants.Enum - **DECLARES_METHOD** -> advanced_achievements_client.constants.Enum._convert (Runtime class dictionary)