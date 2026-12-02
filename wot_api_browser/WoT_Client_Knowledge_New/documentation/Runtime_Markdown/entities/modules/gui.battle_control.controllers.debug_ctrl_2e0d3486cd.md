# gui.battle_control.controllers.debug_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.debug_ctrl
- **Objects:** 37
- **Updated:** 2026-12-02 11:04:03

## Objects

### gui.battle_control.controllers.debug_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/debug_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "DebugController", 
    "IDebugPanel", 
    "IStatisticsCollector", 
    "IViewComponentsController", 
    "TimeInterval", 
    "_UPDATE_INTERVAL", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.DebugController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_update", 
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "statsCollector", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.DebugController._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.DebugController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.DebugController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.DebugController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.DebugController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.DebugController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.DebugController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugPanelUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.DebugController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.DebugController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.DebugController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.DebugController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.DebugController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.IDebugPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateDebugInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.IDebugPanel.updateDebugInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ping, fps, isLaggingNow, fpsReplay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IDebugPanel"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.debug_ctrl.IViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.IViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.IViewComponentsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.IViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.IViewComponentsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.IViewComponentsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.IViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.debug_ctrl.TimeInterval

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.TimeInterval"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.TimeInterval"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.TimeInterval"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.TimeInterval"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.debug_ctrl.TimeInterval"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.debug_ctrl._UPDATE_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.battle_control.controllers.debug_ctrl.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.debug_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.TimeInterval.stop (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.TimeInterval.isStarted (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.TimeInterval.start (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.TimeInterval - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.TimeInterval.restart (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.reset (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.stop (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.update (Runtime property descriptor)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.fini (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.start (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.init (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IStatisticsCollector - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.debug_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.debug_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.debug_ctrl.DebugController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.debug_ctrl.DebugController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.DebugController._update (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.DebugController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.DebugController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.DebugController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.DebugController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.DebugController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.DebugController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.DebugController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.DebugController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.DebugController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.DebugController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IDebugPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.debug_ctrl.IDebugPanel - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IDebugPanel.updateDebugInfo (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.debug_ctrl.IViewComponentsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.debug_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.debug_ctrl.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.debug_ctrl.IViewComponentsController.clearViewComponents (Runtime class dictionary)