# gui.shared.items_parameters.params_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.params_constants
- **Objects:** 25
- **Updated:** 2026-12-02 11:17:04

## Objects

### gui.shared.items_parameters.params_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/params_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AUTOCANNON_SHOT_DISTANCE", 
    "EPSILON", 
    "EXTRAS_CAMOUFLAGE", 
    "HIDDEN_PARAM_DEFAULTS", 
    "ITEM_TYPES", 
    "KPI", 
    "MAX_ART_NOTIFICATION_DELAY_PERK_VAL", 
    "MAX_DAMAGED_MODULES_DETECTION_PERK_VAL", 
    "MAX_VISION_RADIUS", 
    "METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR", 
    "MIN_RELATIVE_VALUE", 
    "MIN_VISION_RADIUS", 
    "MODULES", 
    "ONE_HUNDRED_PERCENTS", 
    "PIERCING_DISTANCES", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.AUTOCANNON_SHOT_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.EXTRAS_CAMOUFLAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

camouflageExtras

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface

### gui.shared.items_parameters.params_constants.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_constants.MAX_ART_NOTIFICATION_DELAY_PERK_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Timers and Scheduling

### gui.shared.items_parameters.params_constants.MAX_DAMAGED_MODULES_DETECTION_PERK_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Detection and Visibility, User Interface

### gui.shared.items_parameters.params_constants.MAX_VISION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.MIN_RELATIVE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.MIN_VISION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

150

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_constants.ONE_HUNDRED_PERCENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.params_constants - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params_constants.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_constants.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_constants.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_constants.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_constants.KPI.Type (Runtime class dictionary)
- gui.shared.items_parameters.params_constants.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_constants.KPI.Name (Runtime class dictionary)