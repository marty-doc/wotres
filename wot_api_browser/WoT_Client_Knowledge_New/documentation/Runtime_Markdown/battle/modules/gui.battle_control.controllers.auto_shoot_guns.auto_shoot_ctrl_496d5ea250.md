# gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl
- **Objects:** 65
- **Updated:** 2026-12-02 11:03:59

## Objects

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AUTO_SHOOT_DEV_BURST_CLAMP", 
    "AUTO_SHOOT_DEV_KEYS", 
    "AutoShootController", 
    "AutoShootControllerFactory", 
    "AutoShootDevCommand", 
    "AutoShootReplayController", 
    "BATTLE_CTRL_ID", 
    "BURST_CONFIRMATION_DELTA", 
    "BURST_VERIFYING_DELTA", 
    "BigWorld", 
    "CallbackDelayer", 
    "CommandMapping", 
    "DevAutoShootController", 
    "DevAutoShootReplayController", 
    "IAutoShootController", 
    "LOG_WARNING", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "clamp", 
    "findFirst", 
    "getPlayerVehicleMechanicComponent", 
    "isAlmostEqual", 
    "round_py2_style_int"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AUTO_SHOOT_DEV_BURST_CLAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AUTO_SHOOT_DEV_KEYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_AutoShootController__cancelBurst", 
    "_AutoShootController__scheduledBurstConfirmation", 
    "_AutoShootController__scheduledBurstVerification", 
    "_AutoShootController__verifyBurst", 
    "_getAutoShootGunCtrl", 
    "_isShootingCmdActive", 
    "_sendBurstCancellation", 
    "_sendBurstConfirmation", 
    "getControllerID", 
    "isBurstActive", 
    "processShootCmd", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAutoShootController", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__cancelBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstVerification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__verifyBurst

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._getAutoShootGunCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._isShootingCmdActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstCancellation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.isBurstActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.processShootCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AUTO_SHOOT_CONTROLLERS_MAP", 
    "createAutoShootController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory.createAutoShootController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLAMP_BURST", 
    "RATE_DOWN", 
    "RATE_SPEED_DOWN", 
    "RATE_SPEED_UP", 
    "RATE_UP", 
    "RESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "processShootCmd"
  ], 
  "bases": [
    "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController.processShootCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BURST_CONFIRMATION_DELTA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BURST_VERIFYING_DELTA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_DevAutoShootController__decreaseRate", 
    "_DevAutoShootController__decreaseRateSpeed", 
    "_DevAutoShootController__increaseRate", 
    "_DevAutoShootController__increaseRateSpeed", 
    "_DevAutoShootController__resetParams", 
    "_DevAutoShootController__tickRate", 
    "_DevAutoShootController__toggleBurstClamping", 
    "_DevAutoShootController__updateDesiredRate", 
    "_DevAutoShootController__updateRateSpeed", 
    "_DevAutoShootController__updateServerRate", 
    "_MAX_RATE", 
    "_MAX_RATE_SPEED", 
    "_MIN_RATE", 
    "_MIN_RATE_SPEED", 
    "_RATES_SEQUENCE", 
    "_RATE_SPEEDS_SEQUENCE", 
    "_RATE_UPDATE_INTERVAL", 
    "_isShootingCmdActive", 
    "_sendBurstCancellation", 
    "_sendBurstConfirmation", 
    "_tickRateCallback", 
    "processAutoShootDevCmd", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRateSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRateSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__resetParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__tickRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__toggleBurstClamping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateDesiredRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, desiredRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateRateSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, desiredRateSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateServerRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestedRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._isShootingCmdActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstCancellation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._tickRateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.processAutoShootDevCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_tickRateCallback", 
    "processAutoShootDevCmd", 
    "processShootCmd"
  ], 
  "bases": [
    "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController._tickRateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processAutoShootDevCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processShootCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isBurstActive", 
    "processShootCmd", 
    "startControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.isBurstActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.processShootCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.getPlayerVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.isAlmostEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **INHERITS** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRateSpeed (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__tickRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateServerRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.processAutoShootDevCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateRateSpeed (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__resetParams (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._isShootingCmdActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateDesiredRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRateSpeed (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__toggleBurstClamping (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstCancellation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._tickRateCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstConfirmation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.isBurstActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController - **INHERITS** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IAutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__verifyBurst (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.isBurstActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._isShootingCmdActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__cancelBurst (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstConfirmation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstVerification (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstCancellation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstConfirmation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._getAutoShootGunCtrl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController - **INHERITS** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController._tickRateCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processAutoShootDevCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory.createAutoShootController (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)