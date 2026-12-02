# gui.impl.lobby.maps_blacklist.maps_blacklist_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.maps_blacklist.maps_blacklist_view
- **Objects:** 346
- **Updated:** 2026-12-02 11:12:32

## Objects

### gui.impl.lobby.maps_blacklist.maps_blacklist_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "AcyclicNotifier", 
    "ArenaType", 
    "CAMOUFLAGE_KINDS", 
    "ExcludedMapsTooltip", 
    "ExcludedMapsTooltipModel", 
    "HANGAR_FILTERED_SOUND_SPACE", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "MENU", 
    "MapStateEnum", 
    "MapsBlackListChanger", 
    "MapsBlackListRemover", 
    "MapsBlackListSetter", 
    "MapsBlacklistDialog", 
    "MapsBlacklistMapFilterModel", 
    "MapsBlacklistSlotModel", 
    "MapsBlacklistView", 
    "MapsBlacklistViewModel", 
    "Notifiable", 
    "PREMIUM_TYPE", 
    "PremiumConfigs", 
    "R", 
    "RS_TIER", 
    "SlotTypeEnum", 
    "SoftException", 
    "SystemMessages", 
    "View", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "_logger", 
    "args2params", 
    "buildSlotsMap", 
    "buildSlotsModels", 
    "decorators", 
    "dependency", 
    "dialogs", 
    "g_playerEvents", 
    "getBuyPremiumUrl", 
    "getExcludedMapsPromoData", 
    "getWotPlusShopUrl", 
    "i18n", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "showShop", 
    "time_formatters", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier._onNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip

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
    "_lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getMapCount", 
    "getMaxCooldownTimeStr", 
    "setMapCount", 
    "setMaxCooldownTimeStr"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMapCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMaxCooldownTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMapCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMaxCooldownTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.HANGAR_FILTERED_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "MAPS_BLACKLIST_SLOT_STATE_ACTIVE", 
    "MAPS_BLACKLIST_SLOT_STATE_ACTIVE_NO_HOVER", 
    "MAPS_BLACKLIST_SLOT_STATE_CHANGE", 
    "MAPS_BLACKLIST_SLOT_STATE_COOLDOWN", 
    "MAPS_BLACKLIST_SLOT_STATE_DISABLED", 
    "MAPS_BLACKLIST_SLOT_STATE_SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListChanger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListRemover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListSetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillOptions", 
    "_getAdditionalData", 
    "_getEvents", 
    "_onLoading", 
    "_onSelectionChanged", 
    "_setContentMessage", 
    "_setTitle"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._fillOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onSelectionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setContentMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapAmount, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapAmount, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getFilterID", 
    "getFilterName", 
    "getSelected", 
    "setFilterID", 
    "setFilterName", 
    "setSelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCooldownTime", 
    "getFiltered", 
    "getMapId", 
    "getSeasonId", 
    "getSlotType", 
    "getState", 
    "setCooldownTime", 
    "setFiltered", 
    "setMapId", 
    "setSeasonId", 
    "setSlotType", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getFiltered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getMapId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setFiltered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setMapId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MapsBlacklistView__applyFilter", 
    "_MapsBlacklistView__gameSession", 
    "_MapsBlacklistView__getDisabledMap", 
    "_MapsBlacklistView__hasFreeOrExpiredSlots", 
    "_MapsBlacklistView__initFilterData", 
    "_MapsBlacklistView__lobbyContext", 
    "_MapsBlacklistView__mapNameToID", 
    "_MapsBlacklistView__onDestroy", 
    "_MapsBlacklistView__onFilterReset", 
    "_MapsBlacklistView__onFilterSelected", 
    "_MapsBlacklistView__onMapAddToBlacklist", 
    "_MapsBlacklistView__onMapRemoveFromBlacklist", 
    "_MapsBlacklistView__onServerSettingsChanged", 
    "_MapsBlacklistView__onShopOpenPremium", 
    "_MapsBlacklistView__onShopOpenWotPlus", 
    "_MapsBlacklistView__onWindowClose", 
    "_MapsBlacklistView__onWotPlusChanged", 
    "_MapsBlacklistView__sendMapChangingRequest", 
    "_MapsBlacklistView__sendMapRemovingRequest", 
    "_MapsBlacklistView__showMapConfirmDialog", 
    "_MapsBlacklistView__update", 
    "_MapsBlacklistView__updateAvailableMaps", 
    "_MapsBlacklistView__updateDisabledMaps", 
    "_MapsBlacklistView__updateMainData", 
    "_MapsBlacklistView__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__getDisabledMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__hasFreeOrExpiredSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__initFilterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__mapNameToID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onDestroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterReset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapAddToBlacklist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapRemoveFromBlacklist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapChangingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapRemovingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__showMapConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateAvailableMaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateDisabledMaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateMainData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exitEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "disabledMaps", 
    "getCooldownTime", 
    "getDisabledMapsType", 
    "getIsFilterApplied", 
    "getMapsFiltersType", 
    "getMapsSelected", 
    "getMapsTotal", 
    "getMapsType", 
    "maps", 
    "mapsFilters", 
    "onBackAction", 
    "onCloseEvent", 
    "onFilterClick", 
    "onFilterReset", 
    "onInitialized", 
    "onMapAddToBlacklistEvent", 
    "onMapRemoveFromBlacklistEvent", 
    "onShopOpenPremium", 
    "onShopOpenWotPlus", 
    "setCooldownTime", 
    "setIsFilterApplied", 
    "setMapsSelected", 
    "setMapsTotal"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.disabledMaps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getDisabledMapsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getIsFilterApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsFiltersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.maps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.mapsFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setIsFilterApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PremiumConfigs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.R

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.RS_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NONE", 
    "PREMIUM", 
    "WOTPLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view._logger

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.buildSlotsMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.buildSlotsModels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.getBuyPremiumUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.getExcludedMapsPromoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.getWotPlusShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListSetter - **INHERITS** -> gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMaxCooldownTimeStr (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMapCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMapCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMaxCooldownTimeStr (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setTitle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._fillOptions (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setContentMessage (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__initFilterData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapRemoveFromBlacklist (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWindowClose (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateAvailableMaps (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenWotPlus (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapRemovingRequest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__update (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterReset (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__getDisabledMap (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onDestroy (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__hasFreeOrExpiredSlots (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateDisabledMaps (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenPremium (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapAddToBlacklist (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateMainData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapChangingRequest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__showMapConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__mapNameToID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__applyFilter (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSlotType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getMapId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSlotType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getState (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setFiltered (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setState (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setMapId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSeasonId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getFiltered (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSeasonId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListRemover - **INHERITS** -> gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListChanger - **INHERITS** -> gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layer (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.uniqueID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.addChild (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cInit (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChildView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFini (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewFlags (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.hide (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.showingStatus (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.show (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cReady (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onHidden (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.load (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onReady (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.soundManager (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChild (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onShown (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroy (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapStates (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onFocus (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.isFocused (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewStatus (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.canBeClosed (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroyWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.setChildView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getViewModel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFocusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.removeChild (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.checkViewFlags (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_level (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.browser_customtitle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.nations (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tank_params (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_full (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.contextmenu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankmen (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderTariff (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.denunciation (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.classesShort (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels_roman (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_short (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsFiltersType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getDisabledMapsType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.mapsFilters (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.disabledMaps (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setIsFilterApplied (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsTotal (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsTotal (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.maps (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getIsFilterApplied (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)