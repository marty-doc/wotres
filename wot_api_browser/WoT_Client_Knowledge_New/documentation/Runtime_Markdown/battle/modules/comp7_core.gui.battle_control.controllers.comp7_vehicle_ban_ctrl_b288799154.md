# comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl
- **Objects:** 31
- **Updated:** 2026-12-02 10:58:31

## Objects

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ArenaPrebattlePhase", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "Comp7VehicleBanController", 
    "Event", 
    "EventManager", 
    "IBattleController", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.ArenaPrebattlePhase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NONE", 
    "PICK", 
    "PREPICK", 
    "VOTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_Comp7VehicleBanController__updatePhase", 
    "bannedVehicles", 
    "candidatesForBan", 
    "chooseVehicleForBan", 
    "confirmBanVehicle", 
    "getArenaPrebattlePhase", 
    "getControllerID", 
    "getPlayerChoiceForBan", 
    "getVehicleCopies", 
    "isVehicleBanEnabled", 
    "startControl", 
    "stopControl", 
    "updatePlayersChoiceForBan", 
    "updateVehicleCopiesInfo", 
    "vehicleBanEndTime", 
    "vehiclePrepickEndTime", 
    "vehiclesListForBan"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.bannedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.candidatesForBan

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.chooseVehicleForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.confirmBanVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getArenaPrebattlePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getPlayerChoiceForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerDatabaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getVehicleCopies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.isVehicleBanEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updatePlayersChoiceForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playersChoiceForBan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updateVehicleCopiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCopiesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehicleBanEndTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclePrepickEndTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclesListForBan

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController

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

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.ArenaPrebattlePhase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.register (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.isVehicleBanEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclesListForBan (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updatePlayersChoiceForBan (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getArenaPrebattlePhase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.chooseVehicleForBan (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getPlayerChoiceForBan (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehicleBanEndTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getVehicleCopies (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.bannedVehicles (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.confirmBanVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updateVehicleCopiesInfo (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.candidatesForBan (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclePrepickEndTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.stopControl (Runtime class dictionary)