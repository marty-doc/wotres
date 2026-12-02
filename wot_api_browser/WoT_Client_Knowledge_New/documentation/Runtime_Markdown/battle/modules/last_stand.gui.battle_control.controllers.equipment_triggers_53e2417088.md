# last_stand.gui.battle_control.controllers.equipment_triggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.equipment_triggers
- **Objects:** 22
- **Updated:** 2026-12-02 11:20:28

## Objects

### last_stand.gui.battle_control.controllers.equipment_triggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_triggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_MARKERS_CONSTS", 
    "_EventArtilleryItem", 
    "_OrderItem", 
    "_ReplayEventArtilleryItem", 
    "_ReplayOrderItem", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers.BATTLE_MARKERS_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "COLORS", 
    "COLOR_GREEN", 
    "COLOR_RED", 
    "COLOR_YELLOW", 
    "VEHICLE_TYPE_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_SPG", 
    "VEHICLE_TYPE_HEAVY_TANK", 
    "VEHICLE_TYPE_LIGHT_TANK", 
    "VEHICLE_TYPE_MEDIUM_AT_SPG", 
    "VEHICLE_TYPE_MEDIUM_SPG", 
    "VEHICLE_TYPE_MEDIUM_TANK", 
    "VEHICLE_TYPE_SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ACTIVATION_COOLDOWN", 
    "_OrderItem__sessionProvider", 
    "_getErrorMsg", 
    "_lastActivationTime", 
    "_needActivateMapCase", 
    "activate", 
    "canActivate", 
    "deactivate", 
    "getAimingControlMode", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._needActivateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReplayOrderItem__sessionProvider", 
    "_needActivateMapCase", 
    "deactivate", 
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem._needActivateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

## Relationships

- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarker (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarkerColor (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.activate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.deactivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._needActivateMapCase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.updateMapCase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.getAimingControlMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._getErrorMsg (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.getAimingControlMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.deactivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem._needActivateMapCase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarker (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarkerColor (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers.BATTLE_MARKERS_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)