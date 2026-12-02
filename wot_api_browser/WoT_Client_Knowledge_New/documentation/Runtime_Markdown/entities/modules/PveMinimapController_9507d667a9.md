# PveMinimapController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/PveMinimapController
- **Objects:** 17
- **Updated:** 2026-12-02 10:57:02

## Objects

### PveMinimapController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PveMinimapController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "PVE_MINIMAP_DEFAULT_BORDERS", 
    "PVE_MINIMAP_DEFAULT_ZOOM", 
    "PveMinimapController", 
    "absolute_import", 
    "events", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### PveMinimapController.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### PveMinimapController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

### PveMinimapController.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

### PveMinimapController.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### PveMinimapController.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

### PveMinimapController.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### PveMinimapController.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Battle Interface and HUD

### PveMinimapController.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### PveMinimapController.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Battle Interface and HUD

### PveMinimapController.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### PveMinimapController.PVE_MINIMAP_DEFAULT_ZOOM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD

### PveMinimapController.PveMinimapController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onAvatarReady", 
    "_sendMinimapBorders", 
    "_sendZoomUpdated", 
    "set_minimapData"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### PveMinimapController.PveMinimapController._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.PveMinimapController"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### PveMinimapController.PveMinimapController._sendMinimapBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.PveMinimapController"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### PveMinimapController.PveMinimapController._sendZoomUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.PveMinimapController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD

### PveMinimapController.PveMinimapController.set_minimapData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveMinimapController.PveMinimapController"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

## Relationships

- PveMinimapController.PveMinimapController - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PveMinimapController.PveMinimapController - **DECLARES_METHOD** -> PveMinimapController.PveMinimapController.set_minimapData (Runtime class dictionary)
- PveMinimapController.PveMinimapController - **DECLARES_METHOD** -> PveMinimapController.PveMinimapController._onAvatarReady (Runtime class dictionary)
- PveMinimapController.PveMinimapController - **DECLARES_METHOD** -> PveMinimapController.PveMinimapController._sendMinimapBorders (Runtime class dictionary)
- PveMinimapController.PveMinimapController - **DECLARES_METHOD** -> PveMinimapController.PveMinimapController._sendZoomUpdated (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PveMinimapController.DynamicScriptComponent - **DECLARES_METHOD** -> PveMinimapController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent - **DECLARES_METHOD** -> PveMinimapController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveMinimapController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- PveMinimapController.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveMinimapController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- PveMinimapController.DynamicScriptComponent - **DECLARES_METHOD** -> PveMinimapController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveMinimapController.DynamicScriptComponent.keyName (Runtime property descriptor)
- PveMinimapController.DynamicScriptComponent - **DECLARES_METHOD** -> PveMinimapController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveMinimapController.DynamicScriptComponent._isValid (Runtime property descriptor)
- PveMinimapController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PveMinimapController - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)