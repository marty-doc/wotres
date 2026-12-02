# gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher
- **Objects:** 88
- **Updated:** 2026-12-02 11:15:25

## Objects

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/pre_queue/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Configs", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapboxController", 
    "LimitedLevelVehiclesWatcher", 
    "MapboxVehiclesWatcher", 
    "RestrictedVehiclesWatcher", 
    "chain", 
    "dependency", 
    "server_settings"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Progression and Economy

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Progression and Economy

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LimitedLevelVehiclesWatcher__itemsCache", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MapboxVehiclesWatcher__itemsCache", 
    "_MapboxVehiclesWatcher__lobbyContext", 
    "_MapboxVehiclesWatcher__mapboxCtrl", 
    "_MapboxVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain.from_iterable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.chain.next (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.MapboxVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.Configs._member_type_ (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)