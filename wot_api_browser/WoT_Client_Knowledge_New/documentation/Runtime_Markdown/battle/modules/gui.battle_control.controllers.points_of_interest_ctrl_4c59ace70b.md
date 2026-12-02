# gui.battle_control.controllers.points_of_interest_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.points_of_interest_ctrl
- **Objects:** 19
- **Updated:** 2026-12-02 11:04:09

## Objects

### gui.battle_control.controllers.points_of_interest_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/points_of_interest_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CGF", 
    "Event", 
    "IPointsOfInterestController", 
    "PoiStateUpdateSystem", 
    "PointsOfInterestController", 
    "_logger", 
    "absolute_import", 
    "findFirst", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getPoiEntity", 
    "getPoiState", 
    "getVehicleCapturingPoiGO", 
    "onPoiCaptured", 
    "onPoiEquipmentUsed", 
    "onPoiInvaderDestroyed"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getVehicleCapturingPoiGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName, entityGameObject, vehicleID, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStateAccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getControllerID", 
    "getPoiEntity", 
    "getPoiState", 
    "getVehicleCapturingPoiGO", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getVehicleCapturingPoiGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName, entityGameObject, vehicleID, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.points_of_interest_ctrl._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.points_of_interest_ctrl.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiState (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getVehicleCapturingPoiGO (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiEntity (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IPointsOfInterestController (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getVehicleCapturingPoiGO (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiState (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiEntity (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)