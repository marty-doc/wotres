# gui.game_control.w2gt_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.w2gt_controller
- **Objects:** 181
- **Updated:** 2026-12-02 11:05:34

## Objects

### gui.game_control.w2gt_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/w2gt_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ArenaType", 
    "AsyncReturn", 
    "BigWorld", 
    "Configs", 
    "GAME", 
    "GuiSettingsBehavior", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IW2GTGameController", 
    "IWebController", 
    "ResponseCodes", 
    "SETTINGS_SECTIONS", 
    "W2GTGameController", 
    "W2gtCache", 
    "W2gtCtx", 
    "WgcgRequestResponse", 
    "_ETAG_FIELD", 
    "_NEW_ACCOUNT_SESSIONS_COUNT", 
    "_NOT_MODIFIED_CODE", 
    "_UPDATED_TIME_FIELD", 
    "_VALIDATE_RESPONSE_FIELDS", 
    "_W2gtResponseData", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "await_callback", 
    "dependency", 
    "g_clientUpdateManager", 
    "getClientVersion", 
    "logging", 
    "namedtuple", 
    "server_settings", 
    "time_utils", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.Configs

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.w2gt_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.w2gt_controller.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.GuiSettingsBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.IItemsCache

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

### gui.game_control.w2gt_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.w2gt_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.w2gt_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.w2gt_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.IW2GTGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getProgress", 
    "getTips", 
    "isEnabled", 
    "isEnabledByServer", 
    "saveProgress", 
    "w2gtConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IW2GTGameController.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IW2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IW2GTGameController.getTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, geometryName, gameplayID, vehRole, vehLevel, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IW2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IW2GTGameController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.IW2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IW2GTGameController.isEnabledByServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.IW2GTGameController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IW2GTGameController.saveProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IW2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IW2GTGameController.w2gtConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.IW2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.w2gt_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.w2gt_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.w2gt_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.w2gt_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.SETTINGS_SECTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_W2GTGameController__addToCache", 
    "_W2GTGameController__applySettingsSection", 
    "_W2GTGameController__clear", 
    "_W2GTGameController__disposeCache", 
    "_W2GTGameController__getFromCache", 
    "_W2GTGameController__isNewPlayer", 
    "_W2GTGameController__isPlayerWinbacker", 
    "_W2GTGameController__isVehicleRestricted", 
    "_W2GTGameController__itemsCache", 
    "_W2GTGameController__lobbyContext", 
    "_W2GTGameController__makeCacheKey", 
    "_W2GTGameController__onServerSettingsSyncCompleted", 
    "_W2GTGameController__onSettingsReady", 
    "_W2GTGameController__onTokensUpdated", 
    "_W2GTGameController__onUpdateW2GTSettings", 
    "_W2GTGameController__requestTips", 
    "_W2GTGameController__serverTime", 
    "_W2GTGameController__settingsCore", 
    "_W2GTGameController__subscribe", 
    "_W2GTGameController__unsubscribe", 
    "_W2GTGameController__updateConfig", 
    "_W2GTGameController__validateResponse", 
    "_W2GTGameController__webCtrl", 
    "_W2GTGameController__writeCache", 
    "getProgress", 
    "getTips", 
    "isEnabled", 
    "isEnabledByServer", 
    "onAccountBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "saveProgress", 
    "w2gtConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IW2GTGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, eTag, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__applySettingsSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__disposeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__getFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, geometryName, gameplayType, vehRole, vehLevel, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__isNewPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__isPlayerWinbacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__isVehicleRestricted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehRole, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__makeCacheKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onServerSettingsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onSettingsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onUpdateW2GTSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__requestTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__serverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__validateResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.getTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.isEnabledByServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.saveProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2GTGameController.w2gtConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller.W2GTGameController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.w2gt_controller.W2gtCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PROGRESS", 
    "_VERSION", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "getData", 
    "getProgress", 
    "isRequestSaved", 
    "saveProgress", 
    "saveRequest"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache.isRequestSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.W2gtCache.saveProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCache.saveRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.W2gtCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getHeaders", 
    "getParams", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "normalizeVehicleRole"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCtx.getHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCtx.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.W2gtCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.w2gt_controller.W2gtCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.W2gtCtx.normalizeVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.W2gtCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.w2gt_controller.WgcgRequestResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clone", 
    "getCode", 
    "getDataByKey", 
    "getHeaderByKey", 
    "isSuccess", 
    "mergeData"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.WgcgRequestResponse.clone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.WgcgRequestResponse.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.WgcgRequestResponse.getDataByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.WgcgRequestResponse.getHeaderByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.WgcgRequestResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller.WgcgRequestResponse.mergeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.w2gt_controller._ETAG_FIELD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

etag

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._NEW_ACCOUNT_SESSIONS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._NOT_MODIFIED_CODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

304

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._UPDATED_TIME_FIELD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Updated

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._W2gtResponseData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_W2gtResponseData(success, responseCode, data)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "responseCode", 
    "success"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._W2gtResponseData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller._W2gtResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._W2gtResponseData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _W2gtResponseData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller._W2gtResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._W2gtResponseData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _W2gtResponseData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.w2gt_controller._W2gtResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._W2gtResponseData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller._W2gtResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._W2gtResponseData.responseCode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller._W2gtResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._W2gtResponseData.success

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.w2gt_controller._W2gtResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.w2gt_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.w2gt_controller.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.w2gt_controller.g_clientUpdateManager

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

### gui.game_control.w2gt_controller.getClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.w2gt_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.w2gt_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.w2gt_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.w2gt_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.w2gt_controller.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.w2gt_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.w2gt_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.w2gt_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.w2gt_controller - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.game_control.w2gt_controller.IW2GTGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.w2gt_controller.IW2GTGameController - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.IW2GTGameController.isEnabledByServer (Runtime property descriptor)
- gui.game_control.w2gt_controller.IW2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IW2GTGameController.getProgress (Runtime class dictionary)
- gui.game_control.w2gt_controller.IW2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IW2GTGameController.saveProgress (Runtime class dictionary)
- gui.game_control.w2gt_controller.IW2GTGameController - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.IW2GTGameController.isEnabled (Runtime property descriptor)
- gui.game_control.w2gt_controller.IW2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IW2GTGameController.getTips (Runtime class dictionary)
- gui.game_control.w2gt_controller.IW2GTGameController - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.IW2GTGameController.w2gtConfig (Runtime property descriptor)
- gui.game_control.w2gt_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.w2gt_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.w2gt_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.w2gt_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.w2gt_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.w2gt_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.w2gt_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.w2gt_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.w2gt_controller.W2gtCtx - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCtx.normalizeVehicleRole (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCtx - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCtx - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCtx.getParams (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCtx - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCtx.isCaching (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCtx - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCtx.getHeaders (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCtx - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCtx.getRequestType (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCtx - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.w2gt_controller._W2gtResponseData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.w2gt_controller._W2gtResponseData - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller._W2gtResponseData.success (Runtime property descriptor)
- gui.game_control.w2gt_controller._W2gtResponseData - **DECLARES_METHOD** -> gui.game_control.w2gt_controller._W2gtResponseData._make (Runtime class dictionary)
- gui.game_control.w2gt_controller._W2gtResponseData - **DECLARES_METHOD** -> gui.game_control.w2gt_controller._W2gtResponseData._replace (Runtime class dictionary)
- gui.game_control.w2gt_controller._W2gtResponseData - **DECLARES_METHOD** -> gui.game_control.w2gt_controller._W2gtResponseData._asdict (Runtime class dictionary)
- gui.game_control.w2gt_controller._W2gtResponseData - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller._W2gtResponseData.responseCode (Runtime property descriptor)
- gui.game_control.w2gt_controller._W2gtResponseData - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller._W2gtResponseData.data (Runtime property descriptor)
- gui.game_control.w2gt_controller.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.w2gt_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.w2gt_controller.W2gtCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache.saveProgress (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache.get (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache.clear (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache.getProgress (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache._getCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache.getData (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache._setCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache.isRequestSaved (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2gtCache - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2gtCache.saveRequest (Runtime class dictionary)
- gui.game_control.w2gt_controller.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.w2gt_controller.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.w2gt_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.w2gt_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.w2gt_controller.WgcgRequestResponse - **INHERITS** -> gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.game_control.w2gt_controller.WgcgRequestResponse - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.WgcgRequestResponse.isSuccess (Runtime class dictionary)
- gui.game_control.w2gt_controller.WgcgRequestResponse - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.WgcgRequestResponse.getHeaderByKey (Runtime class dictionary)
- gui.game_control.w2gt_controller.WgcgRequestResponse - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.WgcgRequestResponse.getDataByKey (Runtime class dictionary)
- gui.game_control.w2gt_controller.WgcgRequestResponse - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.WgcgRequestResponse.mergeData (Runtime class dictionary)
- gui.game_control.w2gt_controller.WgcgRequestResponse - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.WgcgRequestResponse.getCode (Runtime class dictionary)
- gui.game_control.w2gt_controller.WgcgRequestResponse - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.WgcgRequestResponse.clone (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **INHERITS** -> skeletons.gui.game_control.IW2GTGameController (Runtime class __bases__)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__serverTime (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__isVehicleRestricted (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__addToCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController.saveProgress (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__writeCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__clear (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onSettingsReady (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController.onConnected (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.W2GTGameController.w2gtConfig (Runtime property descriptor)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__updateConfig (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__requestTips (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.W2GTGameController.isEnabled (Runtime property descriptor)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.W2GTGameController.isEnabledByServer (Runtime property descriptor)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__validateResponse (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__unsubscribe (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onTokensUpdated (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController.getTips (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__isPlayerWinbacker (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController.onDisconnected (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__isNewPlayer (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController.getProgress (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController.onLobbyInited (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onServerSettingsSyncCompleted (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__disposeCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__applySettingsSection (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__onUpdateW2GTSettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__getFromCache (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__makeCacheKey (Runtime class dictionary)
- gui.game_control.w2gt_controller.W2GTGameController - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.W2GTGameController._W2GTGameController__subscribe (Runtime class dictionary)
- gui.game_control.w2gt_controller - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.game_control.w2gt_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.w2gt_controller.Configs - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.w2gt_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.w2gt_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.w2gt_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.w2gt_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.w2gt_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)