# gui.offers.offers_banner_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.offers.offers_banner_controller
- **Objects:** 148
- **Updated:** 2026-12-02 11:14:46

## Objects

### gui.offers.offers_banner_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/offers/offers_banner_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CachePrefetchResult", 
    "Event", 
    "GuiGlobalSpaceID", 
    "IAppLoader", 
    "IConnectionManager", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IOffersBannerController", 
    "IOffersDataProvider", 
    "LUI_RULES", 
    "OfferBannerWindow", 
    "OffersBannerController", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "partial", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.CachePrefetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.offers.offers_banner_controller.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.offers.offers_banner_controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.offers.offers_banner_controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.offers.offers_banner_controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.offers.offers_banner_controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.offers.offers_banner_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.offers.offers_banner_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.offers.offers_banner_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.offers.offers_banner_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.offers.offers_banner_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.offers.offers_banner_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.offers.offers_banner_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_banner_controller.IOffersBannerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "onHideBanners", 
    "onShowBanners", 
    "showBanners"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersBannerController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersBannerController.hideBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersBannerController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersBannerController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersBannerController.showBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.offers.offers_banner_controller.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_appLoader", 
    "_finalize", 
    "_initialize", 
    "_loaded", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onOffersUpdated", 
    "_uiLoader", 
    "_updateVisibility", 
    "destroyBannerWindow", 
    "isLoaded", 
    "serverSettings", 
    "tryLoad"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow._updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Detection and Visibility, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow.destroyBannerWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OfferBannerWindow.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.offers.offers_banner_controller.OfferBannerWindow.tryLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offerID, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OfferBannerWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_OffersBannerController__hasNotSeenOffers", 
    "_OffersBannerController__iNotSeenOffers", 
    "_OffersBannerController__isHangarViewLoaded", 
    "_OffersBannerController__limitedUIController", 
    "_OffersBannerController__subscribeLui", 
    "_OffersBannerController__unsubscribeLui", 
    "_appLoader", 
    "_connMgr", 
    "_loadBanners", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "showBanners"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersBannerController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__hasNotSeenOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__iNotSeenOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__isHangarViewLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__subscribeLui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__unsubscribeLui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._loadBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.offers.offers_banner_controller.OffersBannerController._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.offers.offers_banner_controller.OffersBannerController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController.hideBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller.OffersBannerController.showBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_banner_controller.OffersBannerController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.offers.offers_banner_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Store and Purchases

### gui.offers.offers_banner_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.offers.offers_banner_controller.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

## Relationships

- gui.offers.offers_banner_controller.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.stop (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.update (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.start (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.offers.offers_banner_controller.IOffersBannerController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersBannerController.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersBannerController.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IOffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OfferBannerWindow._updateVisibility (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OfferBannerWindow._finalize (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.OfferBannerWindow.serverSettings (Runtime property descriptor)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OfferBannerWindow.isLoaded (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OfferBannerWindow.tryLoad (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OfferBannerWindow._onOffersUpdated (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OfferBannerWindow.destroyBannerWindow (Runtime class dictionary)
- gui.offers.offers_banner_controller.OfferBannerWindow - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OfferBannerWindow._initialize (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.offers.offers_banner_controller.IAppLoader - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.offers.offers_banner_controller.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.offers.offers_banner_controller - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.offers.offers_banner_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.offers.offers_banner_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.offers.offers_banner_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.OffersBannerController - **INHERITS** -> skeletons.gui.offers.IOffersBannerController (Runtime class __bases__)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController.fini (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__unsubscribeLui (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.OffersBannerController._serverSettings (Runtime property descriptor)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController._loadBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__iNotSeenOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__subscribeLui (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__isHangarViewLoaded (Runtime property descriptor)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController.init (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController._onConnected (Runtime class dictionary)
- gui.offers.offers_banner_controller.OffersBannerController - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.OffersBannerController._OffersBannerController__hasNotSeenOffers (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.url (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.offers.offers_banner_controller.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.offers.offers_banner_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.offers.offers_banner_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.offers.offers_banner_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.update (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.offers.offers_banner_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.offers.offers_banner_controller.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_banner_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)