# gui.game_control.gift_system_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.gift_system_controller
- **Objects:** 95
- **Updated:** 2026-12-02 11:05:20

## Objects

### gui.game_control.gift_system_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/gift_system_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ClientReqStrategy", 
    "Configs", 
    "Event", 
    "EventManager", 
    "GiftSystemConfig", 
    "GiftSystemController", 
    "GiftSystemHistoryRequester", 
    "GiftSystemWebStateRequester", 
    "IGiftSystemController", 
    "IItemsCache", 
    "ILobbyContext", 
    "absolute_import", 
    "createGiftEventHub", 
    "dependency", 
    "g_clientUpdateManager", 
    "skipNoHubsAction", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.ClientReqStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "AUTO", 
    "DEMAND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.Configs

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.EventManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.gift_system_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_GiftSystemConfig__getItemToEventMap", 
    "_GiftSystemConfig__packEventConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._GiftSystemConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.GiftSystemConfig._GiftSystemConfig__getItemToEventMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemConfig._GiftSystemConfig__packEventConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.GiftSystemConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.GiftSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_GiftSystemController__clear", 
    "_GiftSystemController__createEventHubs", 
    "_GiftSystemController__destroyEventHubs", 
    "_GiftSystemController__itemsCache", 
    "_GiftSystemController__lobbyContext", 
    "_GiftSystemController__onGiftSettingsChanged", 
    "_GiftSystemController__onHistoryReadyChanged", 
    "_GiftSystemController__onHistoryReceived", 
    "_GiftSystemController__onServerSettingsChanged", 
    "_GiftSystemController__onWebStateReadyChanged", 
    "_GiftSystemController__onWebStateReceived", 
    "_GiftSystemController__updateEventHubs", 
    "_GiftSystemController__updateEventHubsSettings", 
    "_GiftSystemController__updateGiftSettings", 
    "_GiftSystemController__updateLobbyState", 
    "_GiftSystemController__updateReadyListening", 
    "fini", 
    "getEventHub", 
    "getSettings", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "requestWebState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGiftSystemController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__createEventHubs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, hubsToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__destroyEventHubs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, hubsToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onGiftSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onHistoryReadyChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHistoryReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onWebStateReadyChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onWebStateReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateEventHubs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, hubsToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateEventHubsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevSettings, newSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateGiftSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateLobbyState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateReadyListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController.getEventHub

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.GiftSystemController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.GiftSystemController.requestWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.GiftSystemHistoryRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doExternalRequest", 
    "_getInvokeDelay"
  ], 
  "bases": [
    "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.GiftSystemHistoryRequester._doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.GiftSystemHistoryRequester._getInvokeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.GiftSystemWebStateRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_GiftSystemWebStateRequester__webController", 
    "_doExternalRequest", 
    "_getInvokeDelay"
  ], 
  "bases": [
    "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.GiftSystemWebStateRequester._doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemWebStateRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.GiftSystemWebStateRequester._getInvokeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.GiftSystemWebStateRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.IGiftSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getEventHub", 
    "getSettings", 
    "onEventHubsCreated", 
    "onEventHubsDestroyed", 
    "requestWebState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IGiftSystemController.getEventHub

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.IGiftSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IGiftSystemController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.IGiftSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.gift_system_controller.IGiftSystemController.requestWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.IGiftSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.gift_system_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.gift_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### gui.game_control.gift_system_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.gift_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.gift_system_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.gift_system_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.gift_system_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.gift_system_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.gift_system_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.gift_system_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.gift_system_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.gift_system_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.gift_system_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gift_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.gift_system_controller.createGiftEventHub

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID, eventSettings, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.skipNoHubsAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.gift_system_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.game_control.gift_system_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.game_control.gift_system_controller.IGiftSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.gift_system_controller.IGiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.IGiftSystemController.getSettings (Runtime class dictionary)
- gui.game_control.gift_system_controller.IGiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.IGiftSystemController.getEventHub (Runtime class dictionary)
- gui.game_control.gift_system_controller.IGiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.IGiftSystemController.requestWebState (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **INHERITS** -> skeletons.gui.game_control.IGiftSystemController (Runtime class __bases__)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onWebStateReadyChanged (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onHistoryReadyChanged (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.getSettings (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.onDisconnected (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.getEventHub (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.requestWebState (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateEventHubsSettings (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.fini (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateEventHubs (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateGiftSettings (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onHistoryReceived (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onGiftSettingsChanged (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController.onLobbyInited (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateLobbyState (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__onWebStateReceived (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__destroyEventHubs (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__clear (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__createEventHubs (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemController - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemController._GiftSystemController__updateReadyListening (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemConfig - **INHERITS** -> helpers.server_settings._GiftSystemConfig (Runtime class __bases__)
- gui.game_control.gift_system_controller.GiftSystemConfig - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemConfig._GiftSystemConfig__getItemToEventMap (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemConfig - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemConfig.defaults (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemConfig - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemConfig._GiftSystemConfig__packEventConfigs (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemConfig - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemConfig.replace (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemHistoryRequester - **INHERITS** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester (Runtime class __bases__)
- gui.game_control.gift_system_controller.GiftSystemHistoryRequester - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemHistoryRequester._getInvokeDelay (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemHistoryRequester - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemHistoryRequester._doExternalRequest (Runtime class dictionary)
- gui.game_control.gift_system_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.gift_system_controller.ClientReqStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.gift_system_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.gift_system_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.gift_system_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.gift_system_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.gift_system_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.gift_system_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.gift_system_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.gift_system_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.gift_system_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.gift_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.gift_system_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.gift_system_controller.GiftSystemWebStateRequester - **INHERITS** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester (Runtime class __bases__)
- gui.game_control.gift_system_controller.GiftSystemWebStateRequester - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemWebStateRequester._getInvokeDelay (Runtime class dictionary)
- gui.game_control.gift_system_controller.GiftSystemWebStateRequester - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.GiftSystemWebStateRequester._doExternalRequest (Runtime class dictionary)
- gui.game_control.gift_system_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.gift_system_controller.Configs - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.gift_system_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.gift_system_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.gift_system_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.gift_system_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.gift_system_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.gift_system_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.gift_system_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.gift_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.gift_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.gift_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.gift_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.gift_system_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.gift_system_controller.Event - **DECLARES_METHOD** -> gui.game_control.gift_system_controller.Event.clear (Runtime class dictionary)