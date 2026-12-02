# gui.battle_control.controllers.battle_field_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.battle_field_ctrl
- **Objects:** 55
- **Updated:** 2026-12-02 11:03:59

## Objects

### gui.battle_control.controllers.battle_field_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/battle_field_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleFieldCtrl", 
    "BigWorld", 
    "Event", 
    "IBattleFieldController", 
    "IBattleFieldListener", 
    "INVALIDATE_OP", 
    "IVehiclesAndPositionsController", 
    "VehicleSpottedStatus", 
    "ViewComponentsController", 
    "_SCOPE", 
    "_logger", 
    "absolute_import", 
    "g_playerEvents", 
    "logging", 
    "typing", 
    "viewitems", 
    "vos_collections"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleFieldCtrl__changeMaxVehicleHealth", 
    "_BattleFieldCtrl__changeVehicleHealth", 
    "_BattleFieldCtrl__clear", 
    "_BattleFieldCtrl__initializeVehiclesInfo", 
    "_BattleFieldCtrl__onTeamChanged", 
    "_BattleFieldCtrl__registerAliveVehicle", 
    "_BattleFieldCtrl__registerDeadVehicle", 
    "_BattleFieldCtrl__setAllyHealth", 
    "_BattleFieldCtrl__setAllyMaxHealth", 
    "_BattleFieldCtrl__setEnemyHealth", 
    "_BattleFieldCtrl__setEnemyMaxHealth", 
    "_BattleFieldCtrl__updateDeadVehicles", 
    "_BattleFieldCtrl__updateSpottedStatus", 
    "_BattleFieldCtrl__updateVehicleHealth", 
    "_BattleFieldCtrl__updateVehiclesHealth", 
    "addVehicleInfo", 
    "getAliveVehicles", 
    "getControllerID", 
    "getCtrlScope", 
    "getVehicleHealthInfo", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "stopVehicleVisual", 
    "updatePositions", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IBattleFieldController", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeMaxVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__initializeVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerAliveVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerDeadVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, currentHealth, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, currentMaxHealth, newMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, currentHealth, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, currentMaxHealth, newMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateSpottedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, vehicleSpottedStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehiclesHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getAliveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getVehicleHealthInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updatePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getAliveVehicles", 
    "setVehicleData", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "stopVehicleVisual"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.getAliveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.battle_field_ctrl.INVALIDATE_OP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCtrlScope", 
    "updatePositions"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.updatePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.battle_field_ctrl.VehicleSpottedStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.battle_field_ctrl._SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_field_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_field_ctrl.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.battle_field_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.battle_field_ctrl.VehicleSpottedStatus - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.INVALIDATE_OP - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.getAliveVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleVisible (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl._SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **INHERITS** -> gui.battle_control.arena_info.interfaces.IBattleFieldController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyMaxHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateSpottedStatus (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getAliveVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeMaxVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateDeadVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyMaxHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleVisible (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getVehicleHealthInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerAliveVehicle (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updatePositions (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__onTeamChanged (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__clear (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerDeadVehicle (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehiclesHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__initializeVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.startControl (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_field_ctrl - **IMPORTS** -> gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.battle_field_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController - **DECLARES_METHOD** -> gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.updatePositions (Runtime class dictionary)