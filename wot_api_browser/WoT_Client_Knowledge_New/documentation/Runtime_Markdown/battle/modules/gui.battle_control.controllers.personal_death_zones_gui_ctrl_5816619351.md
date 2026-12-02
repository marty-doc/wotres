# gui.battle_control.controllers.personal_death_zones_gui_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.personal_death_zones_gui_ctrl
- **Objects:** 21
- **Updated:** 2026-12-02 11:04:09

## Objects

### gui.battle_control.controllers.personal_death_zones_gui_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/personal_death_zones_gui_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "Event", 
    "EventManager", 
    "IBattleController", 
    "PersonalDeathZonesGUIController", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event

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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager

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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_updateWarningNotification", 
    "enteredDeathZones", 
    "getControllerID", 
    "onPlayerEntered", 
    "onPlayerLeft", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController._updateWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.enteredDeathZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deathZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deathZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

## Relationships

- gui.battle_control.controllers.personal_death_zones_gui_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerLeft (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerEntered (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController._updateWarningNotification (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.enteredDeathZones (Runtime property descriptor)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.stopControl (Runtime class dictionary)