# story_mode.visual_script.enums

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.visual_script.enums
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:03

## Objects

### story_mode.visual_script.enums

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/visual_script/enums.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ASPECT", 
    "AwarenessState", 
    "SMAwarenessStateEnum", 
    "VScriptEnum", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.AwarenessState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NOT_SPOTTED", 
    "SPOTTED", 
    "SPOTTING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.AwarenessState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.AwarenessState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode.visual_script.enums.SMAwarenessStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.SMAwarenessStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.SMAwarenessStateEnum"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.SMAwarenessStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.SMAwarenessStateEnum"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.SMAwarenessStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.SMAwarenessStateEnum"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.VScriptEnum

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

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.enums.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- story_mode.visual_script.enums.SMAwarenessStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- story_mode.visual_script.enums.SMAwarenessStateEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.SMAwarenessStateEnum.slotType (Runtime class dictionary)
- story_mode.visual_script.enums.SMAwarenessStateEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.SMAwarenessStateEnum.vs_enum (Runtime class dictionary)
- story_mode.visual_script.enums.SMAwarenessStateEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.SMAwarenessStateEnum.vs_aspects (Runtime class dictionary)
- story_mode.visual_script.enums.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.enums - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.visual_script.enums.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.enums.VScriptEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.VScriptEnum.slotType (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.VScriptEnum.vs_enum (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.VScriptEnum.vs_name (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum - **DECLARES_METHOD** -> story_mode.visual_script.enums.VScriptEnum.vs_aspects (Runtime class dictionary)
- story_mode.visual_script.enums.AwarenessState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.visual_script.enums.AwarenessState - **DECLARES_METHOD** -> story_mode.visual_script.enums.AwarenessState._member_type_ (Runtime class dictionary)