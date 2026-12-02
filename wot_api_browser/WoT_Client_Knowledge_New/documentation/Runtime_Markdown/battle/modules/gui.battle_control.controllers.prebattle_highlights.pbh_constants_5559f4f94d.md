# gui.battle_control.controllers.prebattle_highlights.pbh_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.pbh_constants
- **Objects:** 13
- **Updated:** 2026-12-02 11:04:09

## Objects

### gui.battle_control.controllers.prebattle_highlights.pbh_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "MARKER_X_FACTOR", 
    "MARKER_Y_FACTOR", 
    "TANK_CAMERA_TEMPLATE", 
    "TANK_POS_TEMPLATE", 
    "TANK_SIZE_LOWER_BOUNDS", 
    "TankSizes", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.MARKER_X_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.MARKER_Y_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.TANK_CAMERA_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_camera_{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.TANK_POS_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_top{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.TankSizes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "ORDERED_SIZES", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.TankSizes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)