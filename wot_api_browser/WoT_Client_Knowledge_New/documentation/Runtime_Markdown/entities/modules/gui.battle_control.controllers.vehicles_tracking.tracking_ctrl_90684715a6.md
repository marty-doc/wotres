# gui.battle_control.controllers.vehicles_tracking.tracking_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.vehicles_tracking.tracking_ctrl
- **Objects:** 45
- **Updated:** 2026-12-02 11:04:16

## Objects

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "IVehicleMechanicTrackers", 
    "IVehicleTrackers", 
    "IVehiclesTrackingController", 
    "UNKNOWN_VEHICLE_ID", 
    "VehiclesTrackingController", 
    "_CURR_VEH_KEY", 
    "_TrackersCollection", 
    "_VehicleMechanicTrackers", 
    "_VehicleTrackers", 
    "absolute_import", 
    "createVehicleEntityTracker", 
    "createVehicleMechanicsTracker", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startCurrentMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopCurrentMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startCurrentVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopCurrentVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleMechanicTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.UNKNOWN_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleMechanicTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleTrackers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._CURR_VEH_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_addTracking", 
    "_removeTracking", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._addTracking

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._removeTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener, trackerKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "startCurrentMechanicsTracking", 
    "startMechanicsTracking", 
    "stopCurrentMechanicsTracking", 
    "stopMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startCurrentMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopCurrentMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, mechanics, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "destroy", 
    "startCurrentVehicleTracking", 
    "startVehicleTracking", 
    "stopCurrentVehicleTracking", 
    "stopVehicleTracking", 
    "updateCurrentVehicle"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startCurrentVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopCurrentVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopVehicleTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.updateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.createVehicleEntityTracker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.createVehicleMechanicsTracker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (trackedMechanics)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.updateCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.destroy (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.destroy (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._removeTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection.destroy (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._addTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)