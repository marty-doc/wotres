# last_stand_common.ls_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand_common.ls_utils
- **Objects:** 5
- **Updated:** 2026-12-02 11:21:41

## Objects

### last_stand_common.ls_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/common/last_stand_common/ls_utils/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "TYPE_CHECKING", 
    "_FORMAT_REXP", 
    "_VEH_INFO_ARGS", 
    "absolute_import", 
    "boosters", 
    "formatVehicleInfoString", 
    "getArtefactsIndex", 
    "getShellDescrByName", 
    "nations", 
    "re", 
    "vehicles"
  ]
}

### last_stand_common.ls_utils.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### last_stand_common.ls_utils.formatVehicleInfoString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fmtStr, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### last_stand_common.ls_utils.getArtefactsIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (artefactID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_common.ls_utils.getShellDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells

## Relationships

- last_stand_common.ls_utils - **IMPORTS** -> re (Runtime module namespace reference)
- last_stand_common.ls_utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- last_stand_common.ls_utils - **IMPORTS** -> nations (Runtime module namespace reference)
- last_stand_common.ls_utils - **IMPORTS** -> last_stand_common.ls_utils.boosters (Runtime module namespace reference)