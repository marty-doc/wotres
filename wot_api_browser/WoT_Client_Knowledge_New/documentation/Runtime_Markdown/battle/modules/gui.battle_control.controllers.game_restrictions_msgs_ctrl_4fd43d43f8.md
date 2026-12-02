# gui.battle_control.controllers.game_restrictions_msgs_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.game_restrictions_msgs_ctrl
- **Objects:** 34
- **Updated:** 2026-12-02 11:04:06

## Objects

### gui.battle_control.controllers.game_restrictions_msgs_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "GameRestrictionsMessagesController", 
    "IBattleController", 
    "MessengerEntry", 
    "Notifiable", 
    "R", 
    "SimpleNotifier", 
    "_MAX_TIME", 
    "absolute_import", 
    "backport", 
    "createGameRestrictionsMessagesController", 
    "g_settings", 
    "getArenaStartTime", 
    "getArenaUniqueID", 
    "getAvatarPlayLimits", 
    "getTimeOnArena", 
    "time", 
    "time_utils"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURFEW", 
    "DAILY", 
    "ONE_MIN", 
    "SESSION", 
    "THREE_MIN", 
    "TIME_RESERVE", 
    "TWO_MIN", 
    "WEEKLY", 
    "_GameRestrictionsMessagesController__getClosestSessionTimeNotification", 
    "_GameRestrictionsMessagesController__getCurfew", 
    "_GameRestrictionsMessagesController__getDailyPlayTimeLeft", 
    "_GameRestrictionsMessagesController__getNotificationStr", 
    "_GameRestrictionsMessagesController__getSessionPlayTimeLeft", 
    "_GameRestrictionsMessagesController__getTimeLeft", 
    "_GameRestrictionsMessagesController__getTimeLeftPriority", 
    "_GameRestrictionsMessagesController__getWeeklyPlayTimeLeft", 
    "_GameRestrictionsMessagesController__onBanNotifyHandler", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getClosestSessionTimeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getCurfew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getNotificationStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getSessionPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeftPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__onBanNotifyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.game_restrictions_msgs_ctrl._MAX_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2147483647

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.createGameRestrictionsMessagesController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getArenaStartTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getArenaUniqueID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getAvatarPlayLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getTimeOnArena

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__onBanNotifyHandler (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeftPriority (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getCurfew (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getClosestSessionTimeNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getSessionPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getNotificationStr (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getDailyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.startNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificators (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.clearNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.stopNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificator (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl - **IMPORTS** -> time (Runtime module namespace reference)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)