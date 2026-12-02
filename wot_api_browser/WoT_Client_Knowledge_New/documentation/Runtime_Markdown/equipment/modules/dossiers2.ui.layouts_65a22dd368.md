# dossiers2.ui.layouts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.ui.layouts
- **Objects:** 28
- **Updated:** 2026-12-02 10:58:55

## Objects

### dossiers2.ui.layouts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/ui/layouts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "ACCOUNT_ACHIEVEMENT_LAYOUT", 
    "CHRISTMAS_QUESTS_GROUP", 
    "CLUB_ACHIEVEMENT_LAYOUT", 
    "DOSSIER_TYPE", 
    "FALLOUT_ACHIEVEMENTS_BLOCK_LAYOUT", 
    "FORT_ACHIEVEMENT_LAYOUT", 
    "HE17_QUESTS_GROUP", 
    "HISTORY_BATTLEFIELD_GROUP", 
    "IBlockBuilderWithRecordsLayout", 
    "IGNORED_BY_BATTLE_RESULTS", 
    "MECH_ENGINEER_GROUP", 
    "NEAREST_ACHIEVEMENTS", 
    "NY18_QUESTS_GROUP", 
    "PERSONAL_MISSIONS_GROUP", 
    "RATED7x7_ACHIEVEMENT_LAYOUT", 
    "TANKMAN_ACHIEVEMENT_LAYOUT", 
    "TANK_EXPERT_GROUP", 
    "VEHICLE_ACHIEVEMENT_LAYOUT", 
    "VEHICLE_COLLECTOR_GROUP", 
    "_", 
    "_7x7", 
    "_AB", 
    "_COMMON_DOSSIERS_TYPE", 
    "_CUSTOM_ACHIEVES", 
    "_EXCLUDED_ACHIEVES", 
    "_HIST_BATTLEFIELD_POSTFIX", 
    "_MECH_ENGINEER_PREFIX", 
    "_MODE_ACHIEVEMENTS", 
    "_TANK_EXPERT_PREFIX", 
    "_VEHICLE_COLLECTOR_PREFIX", 
    "_buildComLayoutSet", 
    "_epicBattle", 
    "_fallout", 
    "_getComLayoutRecordID", 
    "_layoutsMap", 
    "_nID", 
    "_single", 
    "_single7x7", 
    "_total", 
    "absolute_import", 
    "achievements", 
    "com_layouts", 
    "defaultdict", 
    "getAchievementsByMode", 
    "getAchievementsLayout", 
    "init", 
    "isAchievementRegistered", 
    "nations", 
    "recordKey", 
    "records", 
    "viewitems", 
    "viewvalues"
  ]
}

### dossiers2.ui.layouts.DOSSIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "build", 
    "name", 
    "recordsLayout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout"
}

### dossiers2.ui.layouts._

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

italy

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.layouts._7x7

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achieveName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts._AB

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

### dossiers2.ui.layouts._COMMON_DOSSIERS_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.ui.layouts._HIST_BATTLEFIELD_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlefield

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic

### dossiers2.ui.layouts._MECH_ENGINEER_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mechanicEngineer

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.layouts._TANK_EXPERT_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tankExpert

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.ui.layouts._VEHICLE_COLLECTOR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectorVehicle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.ui.layouts._buildComLayoutSet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierType, comLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts._epicBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achieveName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### dossiers2.ui.layouts._fallout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achieveName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts._getComLayoutRecordID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts._nID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.ui.layouts._single

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achieveName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts._single7x7

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achieveName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts._total

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achieveName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### dossiers2.ui.layouts.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ui.layouts.defaultdict"
}

### dossiers2.ui.layouts.getAchievementsByMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Progression and Economy

### dossiers2.ui.layouts.getAchievementsLayout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.layouts.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.ui.layouts.isAchievementRegistered

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dossiers2.ui.layouts.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.ui.layouts.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- dossiers2.ui.layouts - **IMPORTS** -> dossiers2.ui.achievements (Runtime module namespace reference)
- dossiers2.ui.layouts - **IMPORTS** -> dossiers2.custom.layouts (Runtime module namespace reference)
- dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout - **DECLARES_METHOD** -> dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.ui.layouts.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.ui.layouts.defaultdict - **DECLARES_METHOD** -> dossiers2.ui.layouts.defaultdict.copy (Runtime class dictionary)
- dossiers2.ui.layouts - **IMPORTS** -> dossiers2.custom.records (Runtime module namespace reference)
- dossiers2.ui.layouts - **IMPORTS** -> nations (Runtime module namespace reference)