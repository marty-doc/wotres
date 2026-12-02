# gui.platform.products_fetcher.user_subscriptions.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.products_fetcher.user_subscriptions.controller
- **Objects:** 136
- **Updated:** 2026-12-02 11:14:58

## Objects

### gui.platform.products_fetcher.user_subscriptions.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/products_fetcher/user_subscriptions/controller.pyc

**Documentation:**

Module takes care of player subscriptions from platform.

Users can buy two types types of subscriptions. One from Steam, one from platform.

Our workflow with this subscriptions is:
1. if player has payed wot+, we will download from platform list of his subscriptions.
2. we will create a list of his subscriptions as list of UserSubscriptions
   in UserSubscriptionsFetchController._fetchResult.products.
2. we will set the state of subscription - active, cancelled.

Subscriptions are updated during lobby/hangar load. Cache is set to 5 minutes.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AsyncReturn", 
    "FetchResult", 
    "IConnectionManager", 
    "IUserSubscriptionsFetchController", 
    "IWebController", 
    "IWotPlusController", 
    "PlatformGetUserSubscriptionsCtx", 
    "PlatformGetUserSubscriptionsParams", 
    "SubscriptionStatus", 
    "UserSubscription", 
    "UserSubscriptionFetchResult", 
    "UserSubscriptionsFetchController", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "listvalues", 
    "logging", 
    "partial", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_CACHE_TTL", 
    "_FetchResult__onTTLTimer", 
    "_clearTimeoutBwCbId", 
    "_isStatus", 
    "getProductByID", 
    "getProducts", 
    "isFailed", 
    "isFailedByTimeout", 
    "isProcessed", 
    "isProductsReady", 
    "isUndefined", 
    "reset", 
    "setFailed", 
    "setFailedByTimeout", 
    "setProcessed", 
    "setProducts", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._FetchResult__onTTLTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._clearTimeoutBwCbId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._isStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProductByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailedByTimeout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProductsReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isUndefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailedByTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, products)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IUserSubscriptionsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Social Features and Communication

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getParams", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "GDPR_SUSPENDED", 
    "INACTIVE", 
    "NEW", 
    "NEXT_PAYMENT_UNAVAILABLE", 
    "WAITING_FOR_PURCHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "billingPeriod", 
    "loadFromData", 
    "nextBillingTime", 
    "platform", 
    "productCode", 
    "status", 
    "subscriptionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription.loadFromData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscriptionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CACHE_TTL", 
    "stop"
  ], 
  "bases": [
    "gui.platform.products_fetcher.fetch_result.FetchResult"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_connectionMgr", 
    "_requestSubscriptions", 
    "_webCtrl", 
    "_wotPlusCtrl", 
    "fini", 
    "getSubscriptions", 
    "init", 
    "platformFetchCtx", 
    "reset"
  ], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController._requestSubscriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.getSubscriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.platformFetchCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.controller.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

## Relationships

- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.invalidate (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.addListener (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.login (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.removeListener (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getLimits (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.start (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.init (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.changeState (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getStateID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IUserSubscriptionsFetchController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.user_subscriptions.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription.loadFromData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult - **INHERITS** -> gui.platform.products_fetcher.fetch_result.FetchResult (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.url (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.getSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController._requestSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.platformFetchCtx (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getState (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getTier (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getRequestType (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isCaching (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getParams (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._isStatus (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailedByTimeout (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProcessed (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProcessed (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProducts (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._FetchResult__onTTLTimer (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailed (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.reset (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isUndefined (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProductsReady (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailed (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailedByTimeout (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProductByID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.controller - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)