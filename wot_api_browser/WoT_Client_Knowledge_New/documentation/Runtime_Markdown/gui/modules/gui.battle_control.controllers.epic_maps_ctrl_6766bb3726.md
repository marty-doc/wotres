# gui.battle_control.controllers.epic_maps_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control.controllers.epic_maps_ctrl
- **Objects:** 23
- **Updated:** 2026-12-02 11:04:04

## Objects

### gui.battle_control.controllers.epic_maps_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/epic_maps_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CommandMapping", 
    "DefaultMapsController", 
    "EpicMapsController", 
    "Event", 
    "INVALID_VEHICLE_POSITION", 
    "Math", 
    "absolute_import", 
    "gui_event_dispatcher"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "getMinimapCellIdByPosition", 
    "getMinimapCellNameById", 
    "getMinimapPositionById", 
    "hasMinimapGrid", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellIdByPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellNameById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapPositionById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "clearViewComponents", 
    "getMinimapCenterPosition", 
    "getMinimapZoomMode", 
    "getVehiclePosition", 
    "overlayActive", 
    "overlayTriggered", 
    "overviewMapScreenVisible", 
    "overviewMapTriggered", 
    "setOverviewMapScreenVisibility", 
    "setViewComponents", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.default_maps_ctrl.DefaultMapsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapCenterPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapZoomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapScreenVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setOverviewMapScreenVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **INHERITS** -> gui.battle_control.controllers.default_maps_ctrl.DefaultMapsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayTriggered (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapTriggered (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getVehiclePosition (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayActive (Runtime property descriptor)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setOverviewMapScreenVisibility (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapScreenVisible (Runtime property descriptor)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapCenterPosition (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapZoomMode (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.battle_control.controllers.epic_maps_ctrl - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.battle_control.controllers.epic_maps_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.epic_maps_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapPositionById (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.hasMinimapGrid (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellNameById (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellIdByPosition (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.clearViewComponents (Runtime class dictionary)