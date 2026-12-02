# gui.impl.lobby.prestige.prestige_profile_technique_views

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.prestige.prestige_profile_technique_views
- **Objects:** 108
- **Updated:** 2026-12-02 11:13:12

## Objects

### gui.impl.lobby.prestige.prestige_profile_technique_views

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "Configs", 
    "IItemsCache", 
    "ILobbyContext", 
    "PrestigeLevelGradesTooltipView", 
    "PrestigeProfileTechniqueCommon", 
    "PrestigeProfileTechniqueEmblemModel", 
    "PrestigeProfileTechniqueEmblemView", 
    "PrestigeProfileTechniqueModel", 
    "PrestigeProfileTechniqueView", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "_logger", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "getCurrentProgress", 
    "getNextGradeLevel", 
    "getVehiclePrestige", 
    "logging", 
    "nextTick", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.Configs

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.Configs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_PrestigeProfileTechniqueCommon__onServerSettingsChange", 
    "_PrestigeProfileTechniqueCommon__onSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkData", 
    "_createViewSettings", 
    "_databaseID", 
    "_getEvents", 
    "_initialize", 
    "_itemsCache", 
    "_lobbyContext", 
    "_selectedVehIntCD", 
    "_updateModel", 
    "setDatabaseID", 
    "setSelectedVehicleIntCD"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._checkData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._createViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setSelectedVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "emblem", 
    "getEmblemType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.emblem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.getEmblemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView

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
    "_createViewSettings", 
    "_updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._createViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getNextEmblemType", 
    "nextEmblem"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.getNextEmblemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.nextEmblem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createViewSettings", 
    "_updateModel", 
    "createToolTipContent", 
    "setDatabaseID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._createViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.R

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views._logger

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.fillPrestigeEmblemModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, level, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.getCurrentProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.getNextGradeLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentLevel, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.prestige.prestige_profile_technique_views.getVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.prestige.prestige_profile_technique_views.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

## Relationships

- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView - **INHERITS** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._createViewSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.getEmblemType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.emblem (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setDatabaseID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setSelectedVehicleIntCD (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._checkData (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._getEvents (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._createViewSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView - **INHERITS** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.setDatabaseID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._createViewSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_profile_technique_views - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.getNextEmblemType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.nextEmblem (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.Configs - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_profile_technique_views.Configs._member_type_ (Runtime class dictionary)