# gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview
- **Objects:** 235
- **Updated:** 2026-12-02 11:13:09

## Objects

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AlertTooltip", 
    "Configs", 
    "GAME", 
    "ILobbyContext", 
    "IPlatoonController", 
    "ISettingsCore", 
    "R", 
    "TiersLimitModel", 
    "TiersLimitSubview", 
    "View", 
    "ViewEvent", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "_strButtons", 
    "backport", 
    "convertTierFilterToList", 
    "dependency", 
    "logging", 
    "toRomanRangeString", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.GAME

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "btnResetSettings", 
    "btnShowSettings", 
    "getBtnResetSettingsType", 
    "getBtnShowSettingsType", 
    "getHasLookingForCaption", 
    "getHasResetButton", 
    "getHasSettingsButton", 
    "getHasTiersCaption", 
    "getIsExpanded", 
    "getIsLight", 
    "getTiers", 
    "setHasLookingForCaption", 
    "setHasResetButton", 
    "setHasSettingsButton", 
    "setHasTiersCaption", 
    "setIsExpanded", 
    "setIsLight", 
    "setTiers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnResetSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnShowSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnResetSettingsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnShowSettingsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasLookingForCaption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasResetButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasSettingsButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasTiersCaption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsExpanded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsLight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasLookingForCaption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasResetButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasSettingsButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasTiersCaption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsExpanded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsLight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_TiersLimitSubview__addListeners", 
    "_TiersLimitSubview__lobbyContext", 
    "_TiersLimitSubview__onMembersUpdate", 
    "_TiersLimitSubview__onReset", 
    "_TiersLimitSubview__onServerSettingsChange", 
    "_TiersLimitSubview__onSettingsChanged", 
    "_TiersLimitSubview__onShow", 
    "_TiersLimitSubview__platoonCtrl", 
    "_TiersLimitSubview__removeListeners", 
    "_TiersLimitSubview__settingsCore", 
    "_TiersLimitSubview__updateSettingsButtonIsPressedState", 
    "_TiersLimitSubview__updateTierFilterString", 
    "_TiersLimitSubview__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTipContent", 
    "hideSettings", 
    "resetState", 
    "setShowCallback", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateTierFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.setShowCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.bbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.contentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.decoratorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.hasArgument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.mouse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.targetViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview._strButtons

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.convertTierFilterToList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierFilter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.toRomanRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasSettingsButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsExpanded (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasLookingForCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnResetSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setTiers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnShowSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnShowSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasResetButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasTiersCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasSettingsButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getTiers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnResetSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsExpanded (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasTiersCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsLight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasLookingForCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasResetButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsLight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.setShowCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onShow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onReset (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateTierFilterString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layer (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.uniqueID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.addChild (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cInit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChildView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewFlags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.showingStatus (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.show (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onHidden (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.load (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.soundManager (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChild (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroy (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoaded (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onFocus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.isFocused (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewStatus (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.canBeClosed (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroyWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.setChildView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFocusChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.removeChild (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.checkViewFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.direction (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getQueueType (Runtime class dictionary)