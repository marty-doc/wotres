# fairplay_violation_types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fairplay_violation_types
- **Objects:** 27
- **Updated:** 2026-12-02 10:58:57

## Objects

### fairplay_violation_types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/fairplay_violation_types.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BASE_VIOLATIONS", 
    "FAIRPLAY_EXCLUDED_ARENA_BONUS_TYPES", 
    "FAIRPLAY_VIOLATIONS_MASKS", 
    "FAIRPLAY_VIOLATIONS_NAMES", 
    "FairplayViolationType", 
    "FairplayViolations", 
    "IS_CLIENT", 
    "PENALTY_TYPES", 
    "R", 
    "ResMgr", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_XML_NAMESPACE", 
    "_readViolations", 
    "absolute_import", 
    "getFairplayViolationLocale", 
    "getPenaltyTypeAndViolationName", 
    "getViolationTypesMask", 
    "getViolationsByMask", 
    "init", 
    "initViolationTypes"
  ]
}

### fairplay_violation_types.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### fairplay_violation_types.FairplayViolationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AFK", 
    "DESERTER", 
    "PRIORITY", 
    "SUICIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fairplay_violation_types.FairplayViolations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fairplay_violation_types.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.FairplayViolations"
}

### fairplay_violation_types.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.FairplayViolations"
}

### fairplay_violation_types.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.FairplayViolations"
}

### fairplay_violation_types.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### fairplay_violation_types.PENALTY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fairplay_violation_types.PENALTY_TYPES._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.PENALTY_TYPES"
}

### fairplay_violation_types.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### fairplay_violation_types.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### fairplay_violation_types.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.ResMgr"
}

**Additional Topics:** Resources and Configuration

### fairplay_violation_types.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.ResMgr"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### fairplay_violation_types.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.ResMgr"
}

**Additional Topics:** Resources and Configuration

### fairplay_violation_types.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, XML and Game Configuration

### fairplay_violation_types.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fairplay_violation_types.ResMgr"
}

**Additional Topics:** Resources and Configuration

### fairplay_violation_types.SoftException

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

**Additional Topics:** Logging and Diagnostics

### fairplay_violation_types._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/fairplay_violation_types.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### fairplay_violation_types._XML_NAMESPACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xmlns:xmlref

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### fairplay_violation_types._readViolations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fairplay_violation_types.getFairplayViolationLocale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### fairplay_violation_types.getPenaltyTypeAndViolationName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fairplayViolations, banDuration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fairplay_violation_types.getViolationTypesMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationsMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fairplay_violation_types.getViolationsByMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationsMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fairplay_violation_types.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fairplay_violation_types.initViolationTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- fairplay_violation_types.FairplayViolationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fairplay_violation_types.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- fairplay_violation_types.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fairplay_violation_types.ResMgr - **DECLARES_METHOD** -> fairplay_violation_types.ResMgr.isInCache (Runtime class dictionary)
- fairplay_violation_types.ResMgr - **DECLARES_METHOD** -> fairplay_violation_types.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- fairplay_violation_types.ResMgr - **DECLARES_METHOD** -> fairplay_violation_types.ResMgr.openSection (Runtime class dictionary)
- fairplay_violation_types.ResMgr - **DECLARES_METHOD** -> fairplay_violation_types.ResMgr.purge (Runtime class dictionary)
- fairplay_violation_types.ResMgr - **DECLARES_METHOD** -> fairplay_violation_types.ResMgr.addToCache (Runtime class dictionary)
- fairplay_violation_types.PENALTY_TYPES - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fairplay_violation_types.PENALTY_TYPES - **DECLARES_METHOD** -> fairplay_violation_types.PENALTY_TYPES._member_type_ (Runtime class dictionary)
- fairplay_violation_types.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fairplay_violation_types.FairplayViolations - **DECLARES_METHOD** -> fairplay_violation_types.FairplayViolations.getViolationsByType (Runtime class dictionary)
- fairplay_violation_types.FairplayViolations - **DECLARES_METHOD** -> fairplay_violation_types.FairplayViolations.setViolationType (Runtime class dictionary)
- fairplay_violation_types.FairplayViolations - **DECLARES_METHOD** -> fairplay_violation_types.FairplayViolations.getViolationType (Runtime class dictionary)