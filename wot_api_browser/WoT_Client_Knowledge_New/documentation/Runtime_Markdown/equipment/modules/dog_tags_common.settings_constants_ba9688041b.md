# dog_tags_common.settings_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dog_tags_common.settings_constants
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:52

## Objects

### dog_tags_common.settings_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/settings_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DT_PDATA_KEY", 
    "Enum", 
    "SETTINGS_POSITIONS", 
    "Settings", 
    "absolute_import"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dog_tags_common.settings_constants.DT_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dogTags

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dog_tags_common.settings_constants.Enum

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dog_tags_common.settings_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.settings_constants.Enum"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dog_tags_common.settings_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.settings_constants.Enum"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dog_tags_common.settings_constants.Settings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "SHOW_DT_TO_KILLER", 
    "SHOW_VICTIMS_DT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dog_tags_common.settings_constants.Settings._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.settings_constants.Settings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

## Relationships

- dog_tags_common.settings_constants.Settings - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.settings_constants.Settings - **DECLARES_METHOD** -> dog_tags_common.settings_constants.Settings._member_type_ (Runtime class dictionary)
- dog_tags_common.settings_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.settings_constants.Enum - **DECLARES_METHOD** -> dog_tags_common.settings_constants.Enum._member_type_ (Runtime class dictionary)
- dog_tags_common.settings_constants.Enum - **DECLARES_METHOD** -> dog_tags_common.settings_constants.Enum._convert (Runtime class dictionary)