# last_stand.gui.game_control.difficulty_level_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.game_control.difficulty_level_controller
- **Objects:** 124
- **Updated:** 2026-12-02 11:20:32

## Objects

### last_stand.gui.game_control.difficulty_level_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/difficulty_level_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "DifficultyLevel", 
    "DifficultyLevelController", 
    "DifficultyLevelToken", 
    "Event", 
    "EventManager", 
    "FUNCTIONAL_FLAG", 
    "IDifficultyLevelController", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILSController", 
    "LAST_STAND_QUEUE_TYPES", 
    "LastStandSquadEntity", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "TOKEN_DIFFICULTY_LEVEL_TO_QUEUE_TYPE", 
    "_Level", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "getFirstNewStatusUnlockLevel", 
    "ls_account_settings", 
    "namedtuple", 
    "prbEntityProperty", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_DifficultyLevelController__setNewStatus", 
    "_getLevelInfo", 
    "_itemsCache", 
    "_onSyncTokensCompleted", 
    "fini", 
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "init", 
    "lsCtrl", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDequeued", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "prbEntity", 
    "selectLevel"
  ], 
  "bases": [
    "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._DifficultyLevelController__setNewStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._onSyncTokensCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelToken

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCESS_REQUIRED", 
    "ALL_LEVELS", 
    "ALWAYS_AVIABLED", 
    "EASY", 
    "HARD", 
    "MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.EventManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.difficulty_level_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.difficulty_level_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Timers and Scheduling

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onLevelsInfoReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accoundDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._setDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._updateEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.currentQueueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.difficulty_level_controller.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller._Level

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Level(queueType, level, isUnlock)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isUnlock", 
    "level", 
    "queueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller._Level._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller._Level._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Level object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller._Level._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Level object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller._Level.isUnlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller._Level.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller._Level.queueType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.difficulty_level_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.difficulty_level_controller.getFirstNewStatusUnlockLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.difficulty_level_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- last_stand.gui.game_control.difficulty_level_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.game_control.difficulty_level_controller.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **INHERITS** -> last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._DifficultyLevelController__setNewStatus (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.fini (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDequeued (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._onSyncTokensCompleted (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.init (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.prbEntity (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller._Level - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller._Level - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller._Level.queueType (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller._Level - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller._Level.level (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller._Level - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller._Level._make (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller._Level - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller._Level._replace (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller._Level - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller._Level._asdict (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller._Level - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller._Level.isUnlock (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller - **IMPORTS** -> last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui.game_control.difficulty_level_controller.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.EventManager - **DECLARES_PROPERTY** -> last_stand.gui.game_control.difficulty_level_controller.EventManager.hasAnyListener (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.EventManager - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.EventManager.clear (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.EventManager - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.EventManager.register (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.difficulty_level_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.game_control.difficulty_level_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelToken - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.Event - **DECLARES_METHOD** -> last_stand.gui.game_control.difficulty_level_controller.Event.clear (Runtime class dictionary)