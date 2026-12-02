# dossiers2.ui.achievements

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.ui.achievements
- **Objects:** 22
- **Updated:** 2026-12-02 10:58:54

## Objects

### dossiers2.ui.achievements

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/ui/achievements.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "ACHIEVEMENT_BLOCK", 
    "ACHIEVEMENT_MODE", 
    "ACHIEVEMENT_SECTION", 
    "ACHIEVEMENT_SECTIONS_INDICES", 
    "ACHIEVEMENT_SECTIONS_ORDER", 
    "ACHIEVEMENT_TYPE", 
    "BADGES_BLOCK", 
    "BATTLE_ACHIEVES_RIGHT", 
    "BATTLE_ACHIEVES_WITH_RIBBON", 
    "BATTLE_APPROACHABLE_ACHIEVES", 
    "BATTLE_HERO_TEXTS", 
    "DEFAULT_WEIGHT", 
    "FORT_BATTLE_ACHIEVES_RIGHT", 
    "HONORED_RANK_RECORD", 
    "IS_WEB", 
    "LOG_CURRENT_EXCEPTION", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_RECORD", 
    "MARK_ON_GUN", 
    "MARK_ON_GUN_RECORD", 
    "RARE_STORAGE_RECORD", 
    "SoftException", 
    "_AB", 
    "_AM", 
    "_AS", 
    "_AT", 
    "_MODE_CONVERTER", 
    "absolute_import", 
    "getMode", 
    "getSection", 
    "getType", 
    "getWeight", 
    "init", 
    "makeAchievesStorageName", 
    "resource_helper"
  ]
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.ACHIEVEMENT_BLOCK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.ACHIEVEMENT_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "EPIC_BATTLE", 
    "HISTORICAL", 
    "RANDOM", 
    "RANKED", 
    "RATED_7X7", 
    "TEAM_7X7"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Progression and Economy

### dossiers2.ui.achievements.ACHIEVEMENT_SECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### dossiers2.ui.achievements.ACHIEVEMENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLASS", 
    "CUSTOM", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.BADGES_BLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

playerBadges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.DEFAULT_WEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Progression and Economy

### dossiers2.ui.achievements.MARK_OF_MASTERY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

markOfMastery

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.MARK_ON_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

marksOnGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Progression and Economy

### dossiers2.ui.achievements._AB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements._AM

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "EPIC_BATTLE", 
    "HISTORICAL", 
    "RANDOM", 
    "RANKED", 
    "RATED_7X7", 
    "TEAM_7X7"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements._AS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements._AT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLASS", 
    "CUSTOM", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.getMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Progression and Economy

### dossiers2.ui.achievements.getSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### dossiers2.ui.achievements.getType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.getWeight

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievesMappingXmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.achievements.makeAchievesStorageName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

## Relationships

- dossiers2.ui.achievements - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- dossiers2.ui.achievements.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)