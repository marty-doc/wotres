# last_stand.gui.game_control.ls_chat_by_difficulty_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.game_control.ls_chat_by_difficulty_controller
- **Objects:** 115
- **Updated:** 2026-12-02 11:20:33

## Objects

### last_stand.gui.game_control.ls_chat_by_difficulty_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/ls_chat_by_difficulty_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "ChannelCarouselEvent", 
    "ChannelFindCriteria", 
    "Configs", 
    "DifficultyLevel", 
    "EVENT_BUS_SCOPE", 
    "GUICommonEvent", 
    "IDifficultyLevelController", 
    "IGlobalListener", 
    "ILSController", 
    "ILSDifficultyChatController", 
    "ILobbyContext", 
    "LAZY_CHANNEL", 
    "LOG_ERROR", 
    "LSDifficultyChatController", 
    "MESSENGER_VIEW_ALIAS", 
    "VIEW_SEARCH_CRITERIA", 
    "WindowLayer", 
    "_defCarouselItemCtx", 
    "absolute_import", 
    "channelsCtrlProperty", 
    "dependency", 
    "g_eventBus", 
    "getClientID4LazyChannel", 
    "getOrder4LazyChannel", 
    "getViewName", 
    "gui", 
    "ls_account_settings", 
    "sf_lobby", 
    "showLazyChannelWindow", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.AccountSettingsKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelCarouselEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ExternalCriteria"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelFindCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelFindCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.DifficultyLevel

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.DifficultyLevel._member_type_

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
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.DifficultyLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.GUICommonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LOBBY_VIEW_LOADED", 
    "LOBBY_VIEW_LOADING"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSDifficultyChatController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSDifficultyChatController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LAZY_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.LAZY_CHANNEL", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LAZY_CHANNEL._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LAZY_CHANNEL"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "SYS_CHANNELS_PARAM_KEY", 
    "_LSDifficultyChatController__clear", 
    "_LSDifficultyChatController__handlerMinimizeAll", 
    "_onServerSettingChanged", 
    "_update", 
    "addChannel", 
    "app", 
    "channelsCtrl", 
    "fini", 
    "isAllChatsDisabled", 
    "isChatEnabled", 
    "isEnabled", 
    "lobbyContext", 
    "lsCtrl", 
    "lsDifficultyCtrl", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "removeChannel", 
    "removeChannels"
  ], 
  "bases": [
    "last_stand.skeletons.ls_global_chat_controller.ILSDifficultyChatController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._LSDifficultyChatController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._LSDifficultyChatController__handlerMinimizeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.isAllChatsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.isChatEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.removeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.removeChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.MESSENGER_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Equipment and Consumables

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.VIEW_SEARCH_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "VIEW_ALIAS", 
    "VIEW_UNIQUE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.VIEW_SEARCH_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_chat_by_difficulty_controller.VIEW_SEARCH_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller._defCarouselItemCtx

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "label", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "canClose", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "isNotified", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "icon", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "order", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "criteria", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "layer", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "openHandler", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "readyData", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "tooltipData", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.channelsCtrlProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.getClientID4LazyChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.getOrder4LazyChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.showLazyChannelWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### last_stand.gui.game_control.ls_chat_by_difficulty_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

## Relationships

- last_stand.gui.game_control.ls_chat_by_difficulty_controller.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSDifficultyChatController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILSDifficultyChatController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.MESSENGER_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher._CarouselItemCtx (Instance found in module global namespace)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller - **IMPORTS** -> last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller - **IMPORTS** -> gui (Runtime module namespace reference)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.GUICommonEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LAZY_CHANNEL - **INHERITS** -> messenger.m_constants.LAZY_CHANNEL (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LAZY_CHANNEL - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LAZY_CHANNEL - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LAZY_CHANNEL._const_type (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.channelsCtrlProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.VIEW_SEARCH_CRITERIA - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.VIEW_SEARCH_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.VIEW_SEARCH_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **INHERITS** -> last_stand.skeletons.ls_global_chat_controller.ILSDifficultyChatController (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._update (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.channelsCtrl (Runtime property descriptor)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.app (Runtime property descriptor)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.removeChannels (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._LSDifficultyChatController__handlerMinimizeAll (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.addChannel (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.removeChannel (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.isChatEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.isAllChatsDisabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._LSDifficultyChatController__clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.LSDifficultyChatController._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelFindCriteria - **INHERITS** -> gui.Scaleform.framework.managers.containers.ExternalCriteria (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelFindCriteria - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ChannelFindCriteria.find (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.Configs - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.Configs._member_type_ (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_chat_by_difficulty_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)