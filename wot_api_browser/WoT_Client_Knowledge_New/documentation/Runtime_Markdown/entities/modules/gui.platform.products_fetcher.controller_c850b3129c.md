# gui.platform.products_fetcher.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.products_fetcher.controller
- **Objects:** 189
- **Updated:** 2026-12-02 11:14:56

## Objects

### gui.platform.products_fetcher.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/products_fetcher/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AsyncReturn", 
    "BigWorld", 
    "FetchController", 
    "FetchResult", 
    "IConnectionManager", 
    "IPlatformRequestController", 
    "IProductFetchController", 
    "IWebController", 
    "PlatformFetchProductListCtx", 
    "ProductDescriptor", 
    "ProductsDownloader", 
    "ProductsFetchController", 
    "Waiting", 
    "WebController", 
    "WebDownloader", 
    "_PlatformProductListParams", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "json", 
    "logging", 
    "partial", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.AsyncReturn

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

### gui.platform.products_fetcher.controller.FetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_connectionMgr", 
    "_fetchResultType", 
    "_onDisconnect", 
    "fini", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchController._fetchResultType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchController._onDisconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult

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

### gui.platform.products_fetcher.controller.FetchResult._FetchResult__onTTLTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult._clearTimeoutBwCbId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult._isStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.getProductByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.isFailed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.isFailedByTimeout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.isProductsReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.isUndefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.setFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.setFailedByTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.setProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.setProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, products)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.FetchResult.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IConnectionManager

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

### gui.platform.products_fetcher.controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.products_fetcher.controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.products_fetcher.controller.IPlatformRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.IPlatformRequestController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.IPlatformRequestController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.IProductFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getProducts", 
    "reset"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IProductFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IProductFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IProductFetchController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IProductFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController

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

### gui.platform.products_fetcher.controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.platform.products_fetcher.controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx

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

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.controller.ProductDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "STOREFRONT_NAMESPACE", 
    "_getFromMetadata", 
    "_getFromParams", 
    "_getImageURL", 
    "claimURL", 
    "description", 
    "destroy", 
    "extendData", 
    "isDescriptorFull", 
    "largeImageURL", 
    "mediumImageURL", 
    "metadata", 
    "name", 
    "productCode", 
    "productID", 
    "productUrl", 
    "shortDescription", 
    "smallImageURL"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor._getFromMetadata

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor._getFromParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor._getImageURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.claimURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.ProductDescriptor.extendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.isDescriptorFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.largeImageURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.mediumImageURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.productCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.productID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.productUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductDescriptor.smallImageURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductsDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DOWNLOAD_WORKERS_LIMIT", 
    "_ProductsDownloader__destroyTimer", 
    "_ProductsDownloader__isDownloadQueueEmpty", 
    "_ProductsDownloader__onTimeoutTimer", 
    "_TIMEOUT", 
    "_onProductDownloaded", 
    "download", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__destroyTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__isDownloadQueueEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__onTimeoutTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader"
}

**Additional Topics:** Timers and Scheduling, Crew and Skills, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.controller.ProductsDownloader._onProductDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, productData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.ProductsDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, products, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.ProductsDownloader.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.ProductsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_createDescriptors", 
    "_requestProducts", 
    "_webCtrl", 
    "dataGetKey", 
    "defaultProductDescriptor", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "platformParams", 
    "productIDToDescriptor", 
    "reset"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.FetchController", 
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.ProductsFetchController._createDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductsFetchController._requestProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.ProductsFetchController.defaultProductDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.controller.ProductsFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.ProductsFetchController.platformFetchCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.ProductsFetchController.platformParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.ProductsFetchController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.platform.products_fetcher.controller.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_WebController__cleanDossiers", 
    "_WebController__onClanEnableChanged", 
    "_WebController__onClanInfoChanged", 
    "_WebController__onServerSettingChanged", 
    "_onClanCacheRead", 
    "_onClanMembersListChanged", 
    "_onProxyDataItemShowByDefault", 
    "changeState", 
    "clearClanCommonDataCache", 
    "compareStates", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getClanInfo", 
    "getLimits", 
    "getRequesterConfig", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "lobbyContext", 
    "login", 
    "onStateUpdated", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "simEnableClan", 
    "simEnableWGCG", 
    "simWGCGEnabled", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "gui.wgcg.subscriptions.WebListeners", 
    "skeletons.gui.web.IWebController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController._WebController__cleanDossiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController._WebController__onClanEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController._WebController__onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController._WebController__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController._onClanCacheRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController._onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController._onProxyDataItemShowByDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController.compareStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.getRequesterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.WebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.WebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.platform.products_fetcher.controller.WebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.WebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.controller.WebController.simEnableClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebController.simEnableWGCG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.simWGCGEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller.WebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WebDownloader__onDownload", 
    "close", 
    "download", 
    "downloadLowPriority", 
    "setPause", 
    "stopped"
  ], 
  "bases": [
    "helpers.web.downloader.IDownloader"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebDownloader._WebDownloader__onDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebDownloader.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebDownloader.downloadLowPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebDownloader.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller.WebDownloader.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.controller._PlatformProductListParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "additional_data", 
    "category", 
    "country", 
    "language", 
    "product_codes", 
    "response_fields", 
    "response_fields_profile", 
    "setCountry", 
    "setFields", 
    "storefront", 
    "wgid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller._PlatformProductListParams.setCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller._PlatformProductListParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller._PlatformProductListParams.setFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.controller._PlatformProductListParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.controller._logger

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

### gui.platform.products_fetcher.controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Store and Purchases

### gui.platform.products_fetcher.controller.partial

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

- gui.platform.products_fetcher.controller._PlatformProductListParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller._PlatformProductListParams - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller._PlatformProductListParams.setCountry (Runtime class dictionary)
- gui.platform.products_fetcher.controller._PlatformProductListParams - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller._PlatformProductListParams.setFields (Runtime class dictionary)
- gui.platform.products_fetcher.controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.products_fetcher.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.controller.ProductDescriptor - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.smallImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.largeImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.claimURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.isDescriptorFull (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.mediumImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.productUrl (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductDescriptor._getFromMetadata (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.shortDescription (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductDescriptor._getImageURL (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.name (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductDescriptor.extendData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductDescriptor.destroy (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductDescriptor._getFromParams (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.FetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchController - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.FetchController._fetchResultType (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchController._onDisconnect (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.products_fetcher.controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.invalidate (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.addListener (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.login (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.removeListener (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getLimits (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IWebController.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.start (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.changeState (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getStateID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.url (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader - **INHERITS** -> helpers.web.downloader.IDownloader (Runtime class __bases__)
- gui.platform.products_fetcher.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebDownloader.downloadLowPriority (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebDownloader.setPause (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.WebDownloader.stopped (Runtime property descriptor)
- gui.platform.products_fetcher.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebDownloader.close (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebDownloader.download (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IProductFetchController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IProductFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IProductFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IProductFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IProductFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult._isStatus (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.setFailedByTimeout (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.FetchResult.isProcessed (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.setProcessed (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.setProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult._FetchResult__onTTLTimer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.setFailed (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.reset (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.FetchResult.isUndefined (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult._clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.FetchResult.isProductsReady (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.FetchResult.isFailed (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.FetchResult.isFailedByTimeout (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.FetchResult.getProductByID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController - **INHERITS** -> gui.platform.products_fetcher.controller.FetchController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductsFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsFetchController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsFetchController._requestProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsFetchController.defaultProductDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsFetchController.platformParams (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsFetchController.platformFetchCtx (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.platform.products_fetcher.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.products_fetcher.controller.ProductsDownloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductsDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsDownloader.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsDownloader._onProductDownloaded (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__destroyTimer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsDownloader.download (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__onTimeoutTimer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__isDownloadQueueEmpty (Runtime property descriptor)
- gui.platform.products_fetcher.controller.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.cancelCallback (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.isOpened (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.rollback (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.show (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.isResumeLocked (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.snapshort (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.close (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.hide (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.resume (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.isSuspended (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.isVisible (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.suspend (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.getWaiting (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting.getWaitingView (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getRequestType (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isCaching (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getParams (Runtime class dictionary)
- gui.platform.products_fetcher.controller - **IMPORTS** -> json (Runtime module namespace reference)
- gui.platform.products_fetcher.controller - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.products_fetcher.controller.IPlatformRequestController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IPlatformRequestController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IPlatformRequestController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IPlatformRequestController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.IPlatformRequestController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **INHERITS** -> gui.wgcg.subscriptions.WebListeners (Runtime class __bases__)
- gui.platform.products_fetcher.controller.WebController - **INHERITS** -> skeletons.gui.web.IWebController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.invalidate (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.simWGCGEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getAccountProfile (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController._WebController__onServerSettingChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getClanDbID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.isLoggedOn (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getRequesterConfig (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.simEnableWGCG (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.sendRequest (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getLimits (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.resyncLogin (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getWebRequester (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController._onClanCacheRead (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.controller.WebController.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.start (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.changeState (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getClanInfo (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.requestUsers (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController._onProxyDataItemShowByDefault (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController._WebController__onClanEnableChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getClanCommonData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.isAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController._WebController__cleanDossiers (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.onStateUpdated (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController._onClanMembersListChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getStateID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.getClanDossier (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.simEnableClan (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.login (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController._WebController__onClanInfoChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.isEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.compareStates (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController - **DECLARES_METHOD** -> gui.platform.products_fetcher.controller.WebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)