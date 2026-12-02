# uilogging.limited_ui.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.limited_ui.constants
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:13

## Objects

### uilogging.limited_ui.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/limited_ui/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Enum", 
    "FEATURE", 
    "LimitedUILogActions", 
    "LimitedUILogItem", 
    "LimitedUILogScreenParent", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.Enum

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

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

limited_ui

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.LimitedUILogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CLICK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.LimitedUILogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.constants.LimitedUILogActions"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.LimitedUILogItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DISABLE_LIMITED_UI_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.LimitedUILogItem._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.constants.LimitedUILogItem"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.limited_ui.constants.LimitedUILogScreenParent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "SETTINGS_WINDOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.limited_ui.constants.LimitedUILogScreenParent._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.constants.LimitedUILogScreenParent"
}

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- uilogging.limited_ui.constants.LimitedUILogScreenParent - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.limited_ui.constants.LimitedUILogScreenParent - **DECLARES_METHOD** -> uilogging.limited_ui.constants.LimitedUILogScreenParent._member_type_ (Runtime class dictionary)
- uilogging.limited_ui.constants.LimitedUILogItem - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.limited_ui.constants.LimitedUILogItem - **DECLARES_METHOD** -> uilogging.limited_ui.constants.LimitedUILogItem._member_type_ (Runtime class dictionary)
- uilogging.limited_ui.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.limited_ui.constants.Enum - **DECLARES_METHOD** -> uilogging.limited_ui.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.limited_ui.constants.Enum - **DECLARES_METHOD** -> uilogging.limited_ui.constants.Enum._convert (Runtime class dictionary)
- uilogging.limited_ui.constants.LimitedUILogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.limited_ui.constants.LimitedUILogActions - **DECLARES_METHOD** -> uilogging.limited_ui.constants.LimitedUILogActions._member_type_ (Runtime class dictionary)