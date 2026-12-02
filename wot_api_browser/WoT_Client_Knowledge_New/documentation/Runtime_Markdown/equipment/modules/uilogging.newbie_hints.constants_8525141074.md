# uilogging.newbie_hints.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.newbie_hints.constants
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.newbie_hints.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/newbie_hints/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AimSetting", 
    "CheckBoxState", 
    "Enum", 
    "FEATURE_NEWBIE_HINTS", 
    "FEATURE_NEWBIE_HINTS_SETTINGS", 
    "NEWBIE_HINTS_RETICLE_MAPPING", 
    "NEWBIE_SETTINGS_RETICLE_PARAMS", 
    "NewbieHintsLogActions", 
    "NewbieHintsLogItems", 
    "NewbieHintsLogViews", 
    "SETTINGS_CHECKBOX_KEYS_MAPPING", 
    "SettingsNewbieTooltips", 
    "TOOLTIP_ID_MAPPING", 
    "TOOLTIP_MIN_VIEW_TIME", 
    "absolute_import", 
    "settings_constants"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.AimSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "OPTIONS", 
    "VIRTUAL_OPTIONS", 
    "_get", 
    "_set", 
    "fromAccountSettings", 
    "pack"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.AimSetting.OPTIONS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.AimSetting._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.AimSetting._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.AimSetting.fromAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.constants.AimSetting.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.CheckBoxState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLE", 
    "ENABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.CheckBoxState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.CheckBoxState"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.Enum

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

### uilogging.newbie_hints.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.FEATURE_NEWBIE_HINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newbie_hints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.FEATURE_NEWBIE_HINTS_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newbie_hints_settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.constants.NewbieHintsLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "APPLY", 
    "CLICK", 
    "WATCHED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.NewbieHintsLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.NewbieHintsLogActions"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.NewbieHintsLogItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BTN_RESET_VIEWED_HINTS", 
    "CHECKBOX_INBATTLE_HINTS", 
    "CHECKBOX_PREBATTLE_HINTS", 
    "TOOLTIP_SETTINGS_INBATTLE_HINTS", 
    "TOOLTIP_SETTINGS_INBATTLE_HINTS_RESET", 
    "TOOLTIP_SETTINGS_PREBATTLE_HINTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.NewbieHintsLogItems._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.NewbieHintsLogItems"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.newbie_hints.constants.NewbieHintsLogViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE", 
    "SETTINGS", 
    "SETTINGS_ARCADE", 
    "SETTINGS_SNIPER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.newbie_hints.constants.NewbieHintsLogViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.NewbieHintsLogViews"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.newbie_hints.constants.SettingsNewbieTooltips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "INBATTLE_HINTS", 
    "INBATTLE_HINTS_RESET", 
    "PREBATTLE_HINTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.constants.SettingsNewbieTooltips._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.constants.SettingsNewbieTooltips"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.constants.TOOLTIP_MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- uilogging.newbie_hints.constants.NewbieHintsLogViews - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogViews - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogViews - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.NewbieHintsLogViews._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.constants.NewbieHintsLogItems - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogItems - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogItems - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.NewbieHintsLogItems._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.newbie_hints.constants.Enum - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.constants.Enum - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.Enum._convert (Runtime class dictionary)
- uilogging.newbie_hints.constants.SettingsNewbieTooltips - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.SettingsNewbieTooltips - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.SettingsNewbieTooltips - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.SettingsNewbieTooltips._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.constants.NewbieHintsLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogActions - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.NewbieHintsLogActions._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.constants.CheckBoxState - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.CheckBoxState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.CheckBoxState - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.CheckBoxState._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.constants - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- uilogging.newbie_hints.constants.AimSetting - **INHERITS** -> account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- uilogging.newbie_hints.constants.AimSetting - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.AimSetting._get (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.AimSetting.fromAccountSettings (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.AimSetting.pack (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.AimSetting.OPTIONS (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting - **DECLARES_METHOD** -> uilogging.newbie_hints.constants.AimSetting._set (Runtime class dictionary)