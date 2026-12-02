# account_helpers.settings_core.migrations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.settings_core.migrations
- **Objects:** 250
- **Updated:** 2026-12-02 10:57:16

## Objects

### account_helpers.settings_core.migrations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/settings_core/migrations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 200, 
  "attribute_names": [
    "BATTLE_EVENTS", 
    "BattleCommStorageKeys", 
    "BattlePassStorageKeys", 
    "BigWorld", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "GAME", 
    "GuiSettingsBehavior", 
    "IIGRController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCache", 
    "LOG_DEBUG", 
    "NEW_SETTINGS_COUNTER", 
    "OnceOnlyHints", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SPGAim", 
    "ScorePanelStorageKeys", 
    "VERSION", 
    "_getSettingsCache", 
    "_initializeDefaultSettings", 
    "_migrateTo100", 
    "_migrateTo101", 
    "_migrateTo102", 
    "_migrateTo103", 
    "_migrateTo104", 
    "_migrateTo105", 
    "_migrateTo106", 
    "_migrateTo107", 
    "_migrateTo108", 
    "_migrateTo109", 
    "_migrateTo11", 
    "_migrateTo110", 
    "_migrateTo111", 
    "_migrateTo112", 
    "_migrateTo113", 
    "_migrateTo114", 
    "_migrateTo115", 
    "_migrateTo116", 
    "_migrateTo117", 
    "_migrateTo118", 
    "_migrateTo119", 
    "_migrateTo12", 
    "_migrateTo120", 
    "_migrateTo121", 
    "_migrateTo122", 
    "_migrateTo123", 
    "_migrateTo124", 
    "_migrateTo125", 
    "_migrateTo126", 
    "_migrateTo127", 
    "_migrateTo128", 
    "_migrateTo129", 
    "_migrateTo13", 
    "_migrateTo130", 
    "_migrateTo131", 
    "_migrateTo132", 
    "_migrateTo133", 
    "_migrateTo134", 
    "_migrateTo135", 
    "_migrateTo136", 
    "_migrateTo137", 
    "_migrateTo138", 
    "_migrateTo139", 
    "_migrateTo14", 
    "_migrateTo140", 
    "_migrateTo141", 
    "_migrateTo142", 
    "_migrateTo143", 
    "_migrateTo144", 
    "_migrateTo145", 
    "_migrateTo146", 
    "_migrateTo147", 
    "_migrateTo148", 
    "_migrateTo149", 
    "_migrateTo15", 
    "_migrateTo150", 
    "_migrateTo151", 
    "_migrateTo152", 
    "_migrateTo153", 
    "_migrateTo154", 
    "_migrateTo155", 
    "_migrateTo156", 
    "_migrateTo157", 
    "_migrateTo158", 
    "_migrateTo159", 
    "_migrateTo16", 
    "_migrateTo160", 
    "_migrateTo161", 
    "_migrateTo162", 
    "_migrateTo17", 
    "_migrateTo18", 
    "_migrateTo19", 
    "_migrateTo20", 
    "_migrateTo21", 
    "_migrateTo22", 
    "_migrateTo23", 
    "_migrateTo24", 
    "_migrateTo25", 
    "_migrateTo26", 
    "_migrateTo27", 
    "_migrateTo28", 
    "_migrateTo29", 
    "_migrateTo3", 
    "_migrateTo30", 
    "_migrateTo31", 
    "_migrateTo32", 
    "_migrateTo33", 
    "_migrateTo34", 
    "_migrateTo35", 
    "_migrateTo36", 
    "_migrateTo37", 
    "_migrateTo38", 
    "_migrateTo39", 
    "_migrateTo4", 
    "_migrateTo40", 
    "_migrateTo41", 
    "_migrateTo42", 
    "_migrateTo43", 
    "_migrateTo44", 
    "_migrateTo45", 
    "_migrateTo46", 
    "_migrateTo47", 
    "_migrateTo48", 
    "_migrateTo49", 
    "_migrateTo5", 
    "_migrateTo50", 
    "_migrateTo51", 
    "_migrateTo52", 
    "_migrateTo53", 
    "_migrateTo54", 
    "_migrateTo55", 
    "_migrateTo56", 
    "_migrateTo57", 
    "_migrateTo58", 
    "_migrateTo59", 
    "_migrateTo6", 
    "_migrateTo60", 
    "_migrateTo61", 
    "_migrateTo62", 
    "_migrateTo63", 
    "_migrateTo64", 
    "_migrateTo65", 
    "_migrateTo66", 
    "_migrateTo67", 
    "_migrateTo68", 
    "_migrateTo69", 
    "_migrateTo7", 
    "_migrateTo70", 
    "_migrateTo71", 
    "_migrateTo72", 
    "_migrateTo73", 
    "_migrateTo74", 
    "_migrateTo75", 
    "_migrateTo76", 
    "_migrateTo77", 
    "_migrateTo78", 
    "_migrateTo79", 
    "_migrateTo8", 
    "_migrateTo80", 
    "_migrateTo81", 
    "_migrateTo82", 
    "_migrateTo83", 
    "_migrateTo84", 
    "_migrateTo85", 
    "_migrateTo86", 
    "_migrateTo87", 
    "_migrateTo88", 
    "_migrateTo89", 
    "_migrateTo9", 
    "_migrateTo90", 
    "_migrateTo91", 
    "_migrateTo92", 
    "_migrateTo93", 
    "_migrateTo94", 
    "_migrateTo95", 
    "_migrateTo96", 
    "_migrateTo97", 
    "_migrateTo98", 
    "_migrateTo99", 
    "_reinitializeDefaultSettings", 
    "_versions", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "lrange", 
    "migrateToVersion", 
    "string", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.BATTLE_EVENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BASE_CAPTURE", 
    "BASE_CAPTURE_DROP", 
    "BLOCKED_DAMAGE", 
    "CREW_PERKS", 
    "ENEMIES_STUN", 
    "ENEMY_ASSIST_STUN", 
    "ENEMY_BURNING", 
    "ENEMY_CRITICAL_HIT", 
    "ENEMY_DETECTION", 
    "ENEMY_DETECTION_DAMAGE", 
    "ENEMY_HP_DAMAGE", 
    "ENEMY_KILL", 
    "ENEMY_RAM_ATTACK", 
    "ENEMY_TRACK_DAMAGE", 
    "ENEMY_WORLD_COLLISION", 
    "EVENT_NAME", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "SHOW_IN_BATTLE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.BattleCommStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ENABLE_BATTLE_COMMUNICATION", 
    "ENABLE_COMMENDATIONS_FEEDBACK", 
    "SHOW_BASE_MARKERS", 
    "SHOW_CALLOUT_MESSAGES", 
    "SHOW_COM_IN_PLAYER_LIST", 
    "SHOW_LOCATION_MARKERS", 
    "SHOW_STICKY_MARKERS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.BattlePassStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DAILY_QUESTS_INTRO_SHOWN", 
    "FLAGS_VERSION", 
    "FLAGS_VERSION_HOLIDAY", 
    "INTRO_SHOWN", 
    "INTRO_VIDEO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.CONTROLS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.DAMAGE_INDICATOR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANIMATION", 
    "DAMAGE_VALUE", 
    "DYNAMIC_INDICATOR", 
    "PRESET_ALLIES", 
    "PRESET_CRITS", 
    "TYPE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Damage and Destruction, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.DAMAGE_LOG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "ASSIST_STUN", 
    "BLOCKED_DAMAGE", 
    "EVENT_POSITIONS", 
    "SHOW_DETAILS", 
    "SHOW_EVENT_TYPES", 
    "TOTAL_DAMAGE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Damage and Destruction, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.GAME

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.GuiSettingsBehavior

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IIGRController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.IIGRController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.IIGRController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.migrations.IItemsCache"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.IItemsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.IItemsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.migrations.IItemsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.IItemsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.IItemsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.migrations.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext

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

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Resources and Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Resources and Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.migrations.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.NEW_SETTINGS_COUNTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newSettingsCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SESSION_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SESSION_STATS.getAccountEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.SESSION_STATS"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SESSION_STATS.getCommonBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.SESSION_STATS"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SESSION_STATS.getEconomicBlockView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.SESSION_STATS"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SESSION_STATS.getEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.SESSION_STATS"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.SESSION_STATS"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SESSION_STATS.getVehiclesEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.migrations.SESSION_STATS"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.settings_core.migrations.SITUATIONAL_PERKS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARMOR_PATCHING", 
    "COMMANDER_COORDINATION", 
    "COMMANDER_EAGLE_EYE", 
    "COMMANDER_EMERGENCY", 
    "COMMANDER_HOLD_LINE", 
    "COMMANDER_STAY_SHARP", 
    "COMMANDER_TUTOR", 
    "DRIVER_BULLETPROOF", 
    "DRIVER_MOTOR_EXPERT", 
    "DRIVER_SUSPENSION_REPAIR", 
    "GUNNER_FOCUS", 
    "GUNNER_LONE_WOLF", 
    "LOADER_DESPERADO", 
    "LOADER_INTUITION", 
    "LOADER_MELEE", 
    "LOADER_SECOND_CHANCE", 
    "RADIOMAN_EXPERT", 
    "RADIOMAN_SIDE_BY_SIDE", 
    "RADIOMAN_THREAT_SEARCH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.SPGAim

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.ScorePanelStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENABLE_TIER_GROUPING", 
    "SHOW_HP_BAR", 
    "SHOW_HP_DIFFERENCE", 
    "SHOW_HP_VALUES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

VERSION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._getSettingsCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._initializeDefaultSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo100

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo101

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo102

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo103

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo104

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo105

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, ___)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo106

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo107

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo108

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo109

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo11

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo110

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo111

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo112

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo113

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo114

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo115

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo116

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo117

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo118

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo119

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo12

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo120

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo121

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo122

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo123

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo124

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo125

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo126

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo127

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo128

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo129

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo13

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo130

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo131

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo132

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo133

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo134

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo135

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo136

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo137

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo138

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo139

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo14

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo140

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo141

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo142

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo143

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo144

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo145

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo146

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo147

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo148

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo149

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo15

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo150

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo151

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo152

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo153

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo154

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo155

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo156

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo157

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo158

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo159

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo16

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo160

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo161

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo162

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo17

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo18

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo19

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo20

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo21

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo22

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo23

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo24

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo25

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo26

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo27

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo28

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo29

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo3

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo30

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo31

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo32

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo33

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo34

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo35

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo36

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo37

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo38

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo39

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo4

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo40

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo41

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo42

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo43

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo44

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo45

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo46

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo47

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo48

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo49

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo5

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo50

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo51

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo52

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo53

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo54

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo55

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo56

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo57

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo58

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo59

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo6

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo60

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo61

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo62

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo63

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo64

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo65

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo66

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo67

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo68

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo69

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo7

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo70

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo71

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo72

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo73

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo74

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo75

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo76

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo77

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo78

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo79

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo80

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo81

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo82

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo83

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo84

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo85

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo86

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo87

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo88

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo89

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo9

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo90

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo91

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo92

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo93

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo94

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo95

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo96

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo97

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo98

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (core, data, initialized)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._migrateTo99

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations._reinitializeDefaultSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.migrateToVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.migrations.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- account_helpers.settings_core.migrations.BATTLE_EVENTS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.DAMAGE_INDICATOR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations - **IMPORTS** -> constants (Runtime module namespace reference)
- account_helpers.settings_core.migrations - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- account_helpers.settings_core.migrations.BattleCommStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations - **IMPORTS** -> string (Runtime module namespace reference)
- account_helpers.settings_core.migrations.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.ScorePanelStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.DAMAGE_LOG - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.SESSION_STATS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.SESSION_STATS - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- account_helpers.settings_core.migrations.SESSION_STATS - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- account_helpers.settings_core.migrations.SESSION_STATS - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- account_helpers.settings_core.migrations.SESSION_STATS - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- account_helpers.settings_core.migrations.SESSION_STATS - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- account_helpers.settings_core.migrations.SESSION_STATS - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- account_helpers.settings_core.migrations.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.SPGAim - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.SITUATIONAL_PERKS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.BattlePassStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.migrations.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.migrations.ISettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.migrations.ISettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.migrations.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ISettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core.migrations.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.settings_core.migrations.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.migrations.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.migrations.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.migrations.IItemsCache.items (Runtime property descriptor)
- account_helpers.settings_core.migrations.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.migrations.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.settings_core.migrations.IItemsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.IItemsCache.update (Runtime class dictionary)
- account_helpers.settings_core.migrations.IItemsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.IItemsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.migrations.IItemsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.IItemsCache.init (Runtime class dictionary)
- account_helpers.settings_core.migrations.IItemsCache - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.settings_core.migrations.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.settings_core.migrations.IIGRController - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.IIGRController.getXPFactor (Runtime class dictionary)
- account_helpers.settings_core.migrations.IIGRController - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.IIGRController.getRoomType (Runtime class dictionary)
- account_helpers.settings_core.migrations - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.settings_core.migrations.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.settings_core.migrations.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.update (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.settings_core.migrations.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.settings_core.migrations.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.migrations.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)