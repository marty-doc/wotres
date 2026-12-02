# gui.battle_control.controllers.vehicle_state_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vehicle_state_ctrl
- **Objects:** 69
- **Updated:** 2026-12-02 11:04:16

## Objects

### gui.battle_control.controllers.vehicle_state_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vehicle_state_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDataNames", 
    "DEVICE_STATE_NORMAL", 
    "Event", 
    "IBattleController", 
    "LOG_CURRENT_EXCEPTION", 
    "SoundGroups", 
    "TimeInterval", 
    "UNKNOWN_VEHICLE_ID", 
    "VEHICLE_UPDATE_INTERVAL", 
    "VEHICLE_VIEW_STATE", 
    "VEHICLE_WAINING_INTERVAL", 
    "VehicleStateController", 
    "VehicleStateReplayPlayer", 
    "VehicleStateReplayRecorder", 
    "_HealthStateHandler", 
    "_SpeedStateHandler", 
    "_StateHandler", 
    "_VehicleUpdater", 
    "absolute_import", 
    "avatar_getter", 
    "createCtrl", 
    "first", 
    "listvalues", 
    "nations", 
    "partial", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.vehicle_state_ctrl.DEVICE_STATE_NORMAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

normal

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController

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

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.UNKNOWN_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_UPDATE_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.03

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_WAINING_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_VehicleStateController__cachedRepairingCallback", 
    "_setup", 
    "_waiting", 
    "getControllerID", 
    "getControllingVehicle", 
    "getControllingVehicleID", 
    "getStateValue", 
    "invalidate", 
    "isInPostmortem", 
    "movingToRespawn", 
    "notifyStateChanged", 
    "refreshObserverVehicleVisual", 
    "refreshVehicleStateValue", 
    "setPlayerVehicle", 
    "startControl", 
    "stopControl", 
    "switchToOther", 
    "switchToPostmortem"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._VehicleStateController__cachedRepairingCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._waiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.invalidate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.isInPostmortem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.movingToRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.notifyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshObserverVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshVehicleStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToOther

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "invalidate"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
  ]
}

**Additional Topics:** Replays and Battle Recording, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder.invalidate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder"
}

**Additional Topics:** Replays and Battle Recording, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HealthStateHandler__health", 
    "_invalidate", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SpeedStateHandler__isOwnVehicle", 
    "_SpeedStateHandler__maxSpeed", 
    "_SpeedStateHandler__speed", 
    "_formatSpeed", 
    "_invalidate", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._formatSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StateHandler__updater", 
    "_invalidate", 
    "clear", 
    "handleStateChange", 
    "notifyStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.handleStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.notifyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_setUpHandlers", 
    "_update", 
    "clear", 
    "handleStateChange", 
    "notifyStateChanged", 
    "start", 
    "stop", 
    "switch", 
    "updateOnce"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._setUpHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.handleStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.notifyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.updateOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.createCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicle_state_ctrl.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.stop (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.isStarted (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.start (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.restart (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler - **INHERITS** -> gui.battle_control.controllers.vehicle_state_ctrl._StateHandler (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._formatSpeed (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer - **INHERITS** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder - **INHERITS** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder.invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.handleStateChange (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.notifyStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._StateHandler._invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler - **INHERITS** -> gui.battle_control.controllers.vehicle_state_ctrl._StateHandler (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler._invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._update (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.handleStateChange (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.notifyStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.stop (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.updateOnce (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.start (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.switch (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._setUpHandlers (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshVehicleStateValue (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._VehicleStateController__cachedRepairingCallback (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshObserverVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getStateValue (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.movingToRespawn (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.notifyStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToOther (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._setup (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._waiting (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.isInPostmortem (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_state_ctrl - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)