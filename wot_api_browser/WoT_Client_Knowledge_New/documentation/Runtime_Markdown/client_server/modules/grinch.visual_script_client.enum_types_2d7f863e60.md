# grinch.visual_script_client.enum_types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/grinch.visual_script_client.enum_types
- **Objects:** 15
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.visual_script_client.enum_types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/visual_script_client/enum_types.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ASPECT", 
    "Any", 
    "MissileLauncherStateEnum", 
    "MissileLauncherStatuses", 
    "VScriptEnum", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.ASPECT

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

### grinch.visual_script_client.enum_types.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.MissileLauncherStateEnum"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.MissileLauncherStateEnum"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.MissileLauncherStateEnum"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.MissileLauncherStatuses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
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

### grinch.visual_script_client.enum_types.MissileLauncherStatuses._member_type_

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
  "owner_class": "grinch.visual_script_client.enum_types.MissileLauncherStatuses"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.visual_script_client.enum_types.VScriptEnum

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

### grinch.visual_script_client.enum_types.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.enum_types.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- grinch.visual_script_client.enum_types.MissileLauncherStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- grinch.visual_script_client.enum_types.MissileLauncherStateEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_name (Runtime class dictionary)
- grinch.visual_script_client.enum_types.MissileLauncherStateEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_enum (Runtime class dictionary)
- grinch.visual_script_client.enum_types.MissileLauncherStateEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_aspects (Runtime class dictionary)
- grinch.visual_script_client.enum_types.MissileLauncherStatuses - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.visual_script_client.enum_types.MissileLauncherStatuses - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.MissileLauncherStatuses._member_type_ (Runtime class dictionary)
- grinch.visual_script_client.enum_types.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.enum_types.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.enum_types.VScriptEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.VScriptEnum.slotType (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.VScriptEnum.vs_enum (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.VScriptEnum.vs_name (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum - **DECLARES_METHOD** -> grinch.visual_script_client.enum_types.VScriptEnum.vs_aspects (Runtime class dictionary)