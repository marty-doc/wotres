# gui.battle_control.controllers.deathzones_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.deathzones_ctrl
- **Objects:** 21
- **Updated:** 2026-12-02 11:04:03

## Objects

### gui.battle_control.controllers.deathzones_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/deathzones_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "DeathZonesController", 
    "IArenaLoadController", 
    "_TimersData", 
    "absolute_import", 
    "namedtuple", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl", 
    "updateDeathZoneWarningNotification"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.updateDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, show, timeToStrike, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl._TimersData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TimersData(timeToStrike, waveDuration)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "timeToStrike", 
    "waveDuration"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl._TimersData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl._TimersData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TimersData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl._TimersData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TimersData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl._TimersData.timeToStrike

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl._TimersData.waveDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.deathzones_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Maps and Environment

## Relationships

- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl._TimersData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl._TimersData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.deathzones_ctrl._TimersData.waveDuration (Runtime property descriptor)
- gui.battle_control.controllers.deathzones_ctrl._TimersData - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl._TimersData._make (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl._TimersData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.deathzones_ctrl._TimersData.timeToStrike (Runtime property descriptor)
- gui.battle_control.controllers.deathzones_ctrl._TimersData - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl._TimersData._replace (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl._TimersData - **DECLARES_METHOD** -> gui.battle_control.controllers.deathzones_ctrl._TimersData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)