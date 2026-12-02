# gui.impl.lobby.account_dashboard.features.premium_account_feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.premium_account_feature
- **Objects:** 92
- **Updated:** 2026-12-02 11:10:24

## Objects

### gui.impl.lobby.account_dashboard.features.premium_account_feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "FeatureItem", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "PREMIUM_TYPE", 
    "PremiumAccountFeature", 
    "dependency", 
    "g_clientUpdateManager", 
    "getBuyPremiumUrl", 
    "replaceNoneKwargsModel", 
    "showShop", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem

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

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController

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

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache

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

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE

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

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PremiumAccountFeature__gameSession", 
    "_PremiumAccountFeature__getStatsRequester", 
    "_PremiumAccountFeature__getTimeLeft", 
    "_PremiumAccountFeature__itemsCache", 
    "_PremiumAccountFeature__lobbyContext", 
    "_PremiumAccountFeature__onClick", 
    "_PremiumAccountFeature__onPremiumStatusChanged", 
    "_PremiumAccountFeature__onSettingsChange", 
    "_PremiumAccountFeature__onStatsChanged", 
    "_PremiumAccountFeature__setPremBonusValues", 
    "_PremiumAccountFeature__startListening", 
    "_PremiumAccountFeature__stopListening", 
    "_PremiumAccountFeature__toPercents", 
    "_PremiumAccountFeature__updatePremState", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__getStatsRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, premType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onPremiumStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onStatsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__setPremBonusValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__toPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__updatePremState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.getBuyPremiumUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_account_feature.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, User Interface

## Relationships

- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__stopListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onPremiumStatusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__getStatsRequester (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__startListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__toPercents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__onStatsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__updatePremState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__setPremBonusValues (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.PremiumAccountFeature._PremiumAccountFeature__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.premium_account_feature - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_account_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)