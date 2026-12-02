# gui.battle_control.controllers.vehicles_tracking.tracking_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vehicles_tracking.tracking_interfaces
- **Objects:** 20
- **Updated:** 2026-12-02 11:04:17

## Objects

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IBattleController", 
    "IVehicleMechanicTrackers", 
    "IVehicleTrackers", 
    "IVehiclesTrackingController", 
    "IVehiclesTrackingWatcher", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "startCurrentMechanicsTracking", 
    "startMechanicsTracking", 
    "stopCurrentMechanicsTracking", 
    "stopMechanicsTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startCurrentMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopCurrentMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "startCurrentVehicleTracking", 
    "startVehicleTracking", 
    "stopCurrentVehicleTracking", 
    "stopVehicleTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startCurrentVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopCurrentVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "vehicleMechanicTrackers", 
    "vehicleTrackers"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleMechanicTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesTrackingCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)