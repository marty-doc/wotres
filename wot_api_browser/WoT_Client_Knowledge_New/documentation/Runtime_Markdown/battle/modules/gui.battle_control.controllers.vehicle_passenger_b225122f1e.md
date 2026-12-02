# gui.battle_control.controllers.vehicle_passenger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vehicle_passenger
- **Objects:** 31
- **Updated:** 2026-12-02 11:04:16

## Objects

### gui.battle_control.controllers.vehicle_passenger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vehicle_passenger/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IVehiclePassengerController", 
    "VehiclePassengerController", 
    "VehiclePassengerInfoWatcher", 
    "absolute_import", 
    "createVehiclePassengerController", 
    "hasVehiclePassengerCtrl", 
    "passenger_ctrl", 
    "passenger_interfaces", 
    "passenger_mixins", 
    "passenger_wrappers", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "currentVehicleID", 
    "isCurrentPlayerVehicle", 
    "isCurrentVehicleAlive", 
    "isCurrentVehicleFPV", 
    "onVehiclePassengerUpdate", 
    "onVehiclePassengerUpdating", 
    "playerVehicleID", 
    "setPlayerVehicle"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.currentVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentPlayerVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.playerVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_VehiclePassengerController__eManager", 
    "_VehiclePassengerController__isCurrentVehicleAlive", 
    "_VehiclePassengerController__isCurrentVehicleFPV", 
    "_VehiclePassengerController__latePassengerUpdate", 
    "_VehiclePassengerController__onVehicleStateUpdated", 
    "_VehiclePassengerController__playerVehicleID", 
    "_VehiclePassengerController__updateCurrentVehicleInfo", 
    "_VehiclePassengerController__updateVehiclePassengerInfo", 
    "_VehiclePassengerController__vehStateCtrl", 
    "_getCurrentVehicle", 
    "currentVehicleID", 
    "getControllerID", 
    "isCurrentPlayerVehicle", 
    "isCurrentVehicleAlive", 
    "isCurrentVehicleFPV", 
    "onVehiclePassengerUpdate", 
    "onVehiclePassengerUpdating", 
    "playerVehicleID", 
    "setPlayerVehicle", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__latePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateCurrentVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateVehiclePassengerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._getCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.currentVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentPlayerVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.playerVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.createVehiclePassengerController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehStateCtrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.hasVehiclePassengerCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_control.controllers.vehicle_passenger - **IMPORTS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger - **IMPORTS** -> gui.battle_control.controllers.vehicle_passenger.passenger_wrappers (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger - **IMPORTS** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger - **IMPORTS** -> gui.battle_control.controllers.vehicle_passenger.passenger_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._getCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateVehiclePassengerInfo (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__latePassengerUpdate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)