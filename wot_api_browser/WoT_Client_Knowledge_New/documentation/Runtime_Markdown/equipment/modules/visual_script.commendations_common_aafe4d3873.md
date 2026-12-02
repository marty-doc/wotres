# visual_script.commendations_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.commendations_common
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.commendations_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/commendations_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LIVE_TAG_TYPES", 
    "LiveTagTypes", 
    "VScriptEnum", 
    "absolute_import", 
    "typing"
  ]
}

### visual_script.commendations_common.LIVE_TAG_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "NAMES", 
    "TOP_ASSIST", 
    "TOP_BLOCK", 
    "TOP_DAMAGE"
  ], 
  "bases": []
}

### visual_script.commendations_common.LiveTagTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.commendations_common.LiveTagTypes.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.commendations_common.LiveTagTypes"
}

### visual_script.commendations_common.LiveTagTypes.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.commendations_common.LiveTagTypes"
}

### visual_script.commendations_common.VScriptEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.commendations_common.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

## Relationships

- visual_script.commendations_common.LiveTagTypes - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.commendations_common.LiveTagTypes - **DECLARES_METHOD** -> visual_script.commendations_common.LiveTagTypes.vs_name (Runtime class dictionary)
- visual_script.commendations_common.LiveTagTypes - **DECLARES_METHOD** -> visual_script.commendations_common.LiveTagTypes.vs_enum (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.commendations_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.commendations_common.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.commendations_common.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.commendations_common.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.commendations_common.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum - **DECLARES_METHOD** -> visual_script.commendations_common.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.commendations_common - **IMPORTS** -> typing (Runtime module namespace reference)