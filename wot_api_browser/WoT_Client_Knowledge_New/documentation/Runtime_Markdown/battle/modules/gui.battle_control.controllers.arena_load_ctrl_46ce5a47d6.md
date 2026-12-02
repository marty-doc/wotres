# gui.battle_control.controllers.arena_load_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.arena_load_ctrl
- **Objects:** 70
- **Updated:** 2026-12-02 11:03:59

## Objects

### gui.battle_control.controllers.arena_load_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/arena_load_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ArenaLoadController", 
    "ArenaLoadPlayer", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "IArenaLoadCtrlListener", 
    "IArenaVehiclesController", 
    "IGameSessionController", 
    "IGameplayLogic", 
    "PlayerEventID", 
    "ViewComponentsController", 
    "absolute_import", 
    "avatar_getter", 
    "createArenaLoadController", 
    "dependency", 
    "uniprof"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_clear", 
    "arenaLoadCompleted", 
    "gameSession", 
    "gameplay", 
    "getControllerID", 
    "invalidateArenaInfo", 
    "setViewComponents", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.arena_load_ctrl.PlayerEventID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController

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

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.arena_load_ctrl.createArenaLoadController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController._clear (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isAdult (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.battle_control.controllers.arena_load_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer - **INHERITS** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.arena_load_ctrl.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateObserver (Runtime class dictionary)