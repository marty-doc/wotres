# gui.impl.lobby.account_dashboard.features.reserve_stock_feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.reserve_stock_feature
- **Objects:** 149
- **Updated:** 2026-12-02 11:10:25

## Objects

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AccountDashboardFeature", 
    "CREDITS_THRESHOLD", 
    "CREDITS_VALUE_KEY", 
    "FREE_XP_THRESHOLD", 
    "FREE_XP_VALUE_KEY", 
    "FeatureItem", 
    "GOLD_VALUE_KEY", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "PREMIUM_TYPE", 
    "PiggyBankConstants", 
    "PremiumConfigs", 
    "RS_TIER", 
    "ReserveStockFeature", 
    "WotPlusAccountDashboardWidgetLogger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getFreeXpEarningVehicles", 
    "getMaxGoldReserveCapacityFromAllTiers", 
    "getOpenTimeHelper", 
    "renewableSubscriptionsConfigSchema", 
    "replaceNoneKwargsModel", 
    "serverSettingsChangeListener", 
    "showPiggyBankView", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.AccountDashboardFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EXCLUDED_MAPS_WIDGET", 
    "RESERVE_WIDGET", 
    "SUBSCRIPTION_WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.AccountDashboardFeature._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.AccountDashboardFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.CREDITS_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

creditsThreshold

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.CREDITS_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

credits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FREE_XP_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freeXpThreshold

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FREE_XP_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freeXP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.GOLD_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController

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

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache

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

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController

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

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE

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

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PiggyBankConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FREE_XP_MAX_AMOUNT", 
    "MAX_AMOUNT", 
    "OPEN_SOON_THRESHOLD_DEFAULT", 
    "PIGGY_BANK", 
    "SMASH_MAX_DELAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PremiumConfigs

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

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.RS_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ReserveStockFeature__isTankPremiumActive", 
    "_ReserveStockFeature__isWotPlusActive", 
    "_ReserveStockFeature__onClick", 
    "_fillModel", 
    "_gameSession", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onConfigModelUpdated", 
    "_onPiggyBankChanged", 
    "_onPremiumNotify", 
    "_onServerSettingsChange", 
    "_onVehiclesInventoryUpdate", 
    "_onWotPlusChanged", 
    "_update", 
    "_wotPlus", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._ReserveStockFeature__isTankPremiumActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._ReserveStockFeature__isWotPlusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._ReserveStockFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onPiggyBankChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onVehiclesInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.WotPlusAccountDashboardWidgetLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logWidgetClickEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.reserve_stock_feature.WotPlusAccountDashboardWidgetLogger"
}

**Additional Topics:** User Interface, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.getFreeXpEarningVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.getMaxGoldReserveCapacityFromAllTiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.getOpenTimeHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.reserve_stock_feature.showPiggyBankView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._ReserveStockFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onPiggyBankChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onVehiclesInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._ReserveStockFeature__isWotPlusActive (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._ReserveStockFeature__isTankPremiumActive (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ReserveStockFeature._onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.WotPlusAccountDashboardWidgetLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.WotPlusAccountDashboardWidgetLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.WotPlusAccountDashboardWidgetLogger - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.AccountDashboardFeature - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.AccountDashboardFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.AccountDashboardFeature._member_type_ (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.PiggyBankConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.reserve_stock_feature.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)