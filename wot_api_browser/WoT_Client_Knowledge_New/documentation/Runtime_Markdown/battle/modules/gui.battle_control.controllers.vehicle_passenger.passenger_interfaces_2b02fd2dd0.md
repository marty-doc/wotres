# gui.battle_control.controllers.vehicle_passenger.passenger_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vehicle_passenger.passenger_interfaces
- **Objects:** 14
- **Updated:** 2026-12-02 11:04:16

## Objects

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IBattleController", 
    "IVehiclePassengerController", 
    "IVehiclePassengerWatcher", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController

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

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController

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

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.currentVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentPlayerVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.playerVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclePassengerCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher.getVehiclePassengerCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)