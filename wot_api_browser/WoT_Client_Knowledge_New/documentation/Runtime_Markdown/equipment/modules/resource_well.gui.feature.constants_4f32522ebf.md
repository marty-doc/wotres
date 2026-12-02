# resource_well.gui.feature.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.feature.constants
- **Objects:** 13
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.feature.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/feature/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CHANNEL_NAME_PREFIX", 
    "DEFAULT_SEASON_NUMBER", 
    "Enum", 
    "PurchaseMode", 
    "ResourceType", 
    "UNAVAILABLE_REWARD_ERROR", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.CHANNEL_NAME_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

suv_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.DEFAULT_SEASON_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.Enum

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

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.constants.Enum"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.constants.Enum"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.PurchaseMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Store and Purchases

### resource_well.gui.feature.constants.PurchaseMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.constants.PurchaseMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Store and Purchases

### resource_well.gui.feature.constants.ResourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BLUEPRINTS", 
    "CURRENCY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getMember"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.ResourceType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.constants.ResourceType"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.ResourceType.getMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.constants.ResourceType"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.constants.UNAVAILABLE_REWARD_ERROR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UNAVAILABLE_REWARD_ERROR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.constants._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Resources and Configuration

## Relationships

- resource_well.gui.feature.constants.PurchaseMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.constants.PurchaseMode - **DECLARES_METHOD** -> resource_well.gui.feature.constants.PurchaseMode._member_type_ (Runtime class dictionary)
- resource_well.gui.feature.constants - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.gui.feature.constants - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.feature.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.constants.Enum - **DECLARES_METHOD** -> resource_well.gui.feature.constants.Enum._member_type_ (Runtime class dictionary)
- resource_well.gui.feature.constants.Enum - **DECLARES_METHOD** -> resource_well.gui.feature.constants.Enum._convert (Runtime class dictionary)
- resource_well.gui.feature.constants.ResourceType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.constants.ResourceType - **DECLARES_METHOD** -> resource_well.gui.feature.constants.ResourceType._member_type_ (Runtime class dictionary)
- resource_well.gui.feature.constants.ResourceType - **DECLARES_METHOD** -> resource_well.gui.feature.constants.ResourceType.getMember (Runtime class dictionary)