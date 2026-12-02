# gui.impl.lobby.prestige.prestige_hangar_entry_point_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.prestige.prestige_hangar_entry_point_view
- **Objects:** 88
- **Updated:** 2026-12-02 11:13:12

## Objects

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/prestige/prestige_hangar_entry_point_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Configs", 
    "DEFAULT_PRESTIGE", 
    "IItemsCache", 
    "ILobbyContext", 
    "PrestigeHangarEntryPointModel", 
    "PrestigeHangarEntryPointView", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "g_currentVehicle", 
    "getCurrentProgress", 
    "getVehiclePrestige", 
    "logging", 
    "showPrestigeVehicleStats"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.DEFAULT_PRESTIGE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "currentLevel", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "remainingPoints", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "onShowInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PrestigeHangarEntryPointView__itemsCache", 
    "_PrestigeHangarEntryPointView__lobbyContext", 
    "_PrestigeHangarEntryPointView__onCurrentVehicleChanged", 
    "_PrestigeHangarEntryPointView__onServerSettingsChange", 
    "_PrestigeHangarEntryPointView__onShowInfoClick", 
    "_PrestigeHangarEntryPointView__onSyncCompleted", 
    "_PrestigeHangarEntryPointView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onShowInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.fillPrestigeEmblemModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, level, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.getCurrentProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.getVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.prestige.prestige_hangar_entry_point_view.showPrestigeVehicleStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut (Instance found in module global namespace)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onShowInfoClick (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onCurrentVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointView._PrestigeHangarEntryPointView__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.prestige.prestige_hangar_entry_point_view.PrestigeHangarEntryPointModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_hangar_entry_point_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)