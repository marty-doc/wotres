# gui.battle_control.controllers.vehicles_tracking

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vehicles_tracking
- **Objects:** 19
- **Updated:** 2026-12-02 11:04:16

## Objects

### gui.battle_control.controllers.vehicles_tracking

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vehicles_tracking/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IVehiclesTrackingController", 
    "VehiclesTrackingController", 
    "VehiclesTrackingWatcher", 
    "absolute_import", 
    "createVehiclesTrackingController", 
    "hasVehiclesTrackingCtrl", 
    "tracking_ctrl", 
    "tracking_interfaces", 
    "tracking_mixins", 
    "tracking_wrappers", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController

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

### gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleMechanicTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehiclesTrackingController__onVehiclePassengerUpdate", 
    "getControllerID", 
    "startControl", 
    "stopControl", 
    "vehicleMechanicTrackers", 
    "vehicleTrackers"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleMechanicTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclesTrackingCtrl", 
    "startCurrentVehicleMechanicsTracking", 
    "startVehicleMechanicsTracking", 
    "stopCurrentVehicleMechanicsTracking", 
    "stopVehicleMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.createVehiclesTrackingController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehiclePassengerCtrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.hasVehiclesTrackingCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlName=vehiclesTrackingCtrl, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_control.controllers.vehicles_tracking - **IMPORTS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking - **IMPORTS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking - **IMPORTS** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking - **IMPORTS** -> gui.battle_control.controllers.vehicles_tracking.tracking_wrappers (Runtime module namespace reference)