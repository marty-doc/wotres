# gui.battle_control.controllers.period_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.period_ctrl
- **Objects:** 115
- **Updated:** 2026-12-02 11:04:08

## Objects

### gui.battle_control.controllers.period_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/period_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ArenaPeriodController", 
    "ArenaPeriodPlayer", 
    "ArenaPeriodRecorder", 
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "COUNTDOWN_STATE", 
    "IAbstractPeriodView", 
    "IArenaPeriodController", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "IPlayersPanelsSwitcher", 
    "ITimersBar", 
    "PlayerEventID", 
    "ViewComponentsController", 
    "_COUNTDOWN_HIDE_SPEED", 
    "_PERIOD", 
    "_START_NOTIFICATION_TIME", 
    "absolute_import", 
    "createPeriodCtrl", 
    "dependency", 
    "event_dispatcher", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_ArenaPeriodController__clearCallback", 
    "_ArenaPeriodController__invokeAdditionInfoUpdate", 
    "_ArenaPeriodController__invokeViewPeriodUpdate", 
    "_ArenaPeriodController__setCallback", 
    "_ArenaPeriodController__tick", 
    "_arenaVisitor", 
    "_battleCtx", 
    "_calculate", 
    "_callbackID", 
    "_cdState", 
    "_countdown", 
    "_doNotify", 
    "_endTime", 
    "_gameplay", 
    "_getHideSpeed", 
    "_getTickInterval", 
    "_hideCountdown", 
    "_hideTotalTime", 
    "_isNotified", 
    "_length", 
    "_period", 
    "_playingTime", 
    "_setArenaWinStatus", 
    "_setCountdown", 
    "_setPlayingTimeOnArena", 
    "_setTotalTime", 
    "_switcherState", 
    "_timeNotifications", 
    "_totalTime", 
    "_ttState", 
    "_updateCountdown", 
    "addRemainingTimeNotification", 
    "getControllerID", 
    "getEndTime", 
    "getLength", 
    "getPeriod", 
    "invalidatePeriodInfo", 
    "setPeriodInfo", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeAdditionInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeViewPeriodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__setCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._calculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._doNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getHideSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getTickInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, floatLength)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setArenaWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setCountdown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setPlayingTimeOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._updateCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.addRemainingTimeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minutes, seconds, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** User Interface, Battle Logic

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ArenaPeriodPlayer__replay", 
    "_calculate", 
    "_doNotify", 
    "_getHideSpeed", 
    "_getTickInterval", 
    "_setPlayingTimeOnArena", 
    "_setTotalTime", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._calculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._doNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getHideSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getTickInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, floatLength)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setPlayingTimeOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ArenaPeriodRecorder__onDisconnected", 
    "_ArenaPeriodRecorder__onReplayStopped", 
    "_ArenaPeriodRecorder__recorder", 
    "_calculate", 
    "connectionMgr", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onReplayStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._calculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.period_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.period_ctrl.COUNTDOWN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.controllers.period_ctrl.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setInitialMode", 
    "setLargeMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setInitialMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setLargeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.controllers.period_ctrl.ITimersBar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setCountdown", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ITimersBar.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ITimersBar.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ITimersBar.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ITimersBar.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ITimersBar.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.ITimersBar.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.period_ctrl.PlayerEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.period_ctrl.ViewComponentsController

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

### gui.battle_control.controllers.period_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.period_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.period_ctrl._COUNTDOWN_HIDE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.battle_control.controllers.period_ctrl._PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.period_ctrl._START_NOTIFICATION_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.period_ctrl.createPeriodCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.period_ctrl.ITimersBar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ITimersBar - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ITimersBar.hideCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ITimersBar.setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ITimersBar.setState (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ITimersBar.hideTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ITimersBar.updateBattleCtx (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ITimersBar.setCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **INHERITS** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._calculate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._doNotify (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getHideSpeed (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.startControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setPlayingTimeOnArena (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getTickInterval (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.COUNTDOWN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.isConnected (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.areaID (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.loginName (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.disconnect (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.url (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.databaseID (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setInitialMode (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setLargeMode (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._calculate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._doNotify (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getEndTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getTickInterval (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._updateCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getLength (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.addRemainingTimeNotification (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeAdditionInfoUpdate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setArenaWinStatus (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__tick (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getHideSpeed (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeViewPeriodUpdate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__clearCallback (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setPlayingTimeOnArena (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getPeriod (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__setCallback (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder - **INHERITS** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onReplayStopped (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._calculate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onDisconnected (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.startControl (Runtime class dictionary)