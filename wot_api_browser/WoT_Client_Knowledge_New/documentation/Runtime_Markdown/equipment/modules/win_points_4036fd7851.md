# win_points

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/win_points
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:50

## Objects

### win_points

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/win_points.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DamageSettings", 
    "FLAG_TYPES", 
    "ResMgr", 
    "SoftException", 
    "WinPointsSettings", 
    "WinPointsSoloSettings", 
    "WinPointsTeamOrSoloSettings", 
    "WinPointsTeamSettings", 
    "_CONFIG_FILE", 
    "absolute_import", 
    "g_cache", 
    "init"
  ]
}

### win_points.DamageSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Resources and Configuration, XML and Game Configuration

### win_points.FLAG_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "RANGE", 
    "SMALL"
  ], 
  "bases": []
}

### win_points.SoftException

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

### win_points.WinPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "pointsForDamage", 
    "pointsForKill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### win_points.WinPointsSettings.pointsForDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSolo, forVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "win_points.WinPointsSettings"
}

**Additional Topics:** Damage and Destruction, Resources and Configuration, XML and Game Configuration

### win_points.WinPointsSettings.pointsForKill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSolo, forVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "win_points.WinPointsSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### win_points.WinPointsSoloSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### win_points.WinPointsTeamOrSoloSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### win_points.WinPointsTeamSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### win_points._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/win_points.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### win_points.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- win_points.WinPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- win_points.WinPointsSettings - **DECLARES_METHOD** -> win_points.WinPointsSettings.pointsForDamage (Runtime class dictionary)
- win_points.WinPointsSettings - **DECLARES_METHOD** -> win_points.WinPointsSettings.pointsForKill (Runtime class dictionary)
- win_points - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- win_points.DamageSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- win_points.WinPointsTeamSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- win_points.WinPointsSoloSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- win_points.WinPointsTeamOrSoloSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- win_points.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)