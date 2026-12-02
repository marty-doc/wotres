# gui.entitlements.entitlements_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.entitlements.entitlements_controller
- **Objects:** 79
- **Updated:** 2026-12-02 11:05:00

## Objects

### gui.entitlements.entitlements_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/entitlements/entitlements_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AgateEntitlementsModel", 
    "AsyncReturn", 
    "ENTITLEMENTS", 
    "EntitlementsController", 
    "Event", 
    "IEntitlementsController", 
    "IWebController", 
    "InventoryEntitlementsCtx", 
    "WebControllerStates", 
    "_logger", 
    "adisp_process", 
    "await_callback", 
    "dependency", 
    "iterConsumers", 
    "logging", 
    "nextTick", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_AgateEntitlementsModel__balance", 
    "_AgateEntitlementsModel__getDictFromResponseList", 
    "_AgateEntitlementsModel__onHoldConsumed", 
    "_AgateEntitlementsModel__onHoldGranted", 
    "_AgateEntitlementsModel__parseResponseData", 
    "_AgateEntitlementsModel__updateData", 
    "clear", 
    "getBalanceEntitlement", 
    "getBalanceEntitlements", 
    "getHoldConsumedEntitlement", 
    "getHoldConsumedEntitlements", 
    "getHoldGrantedEntitlement", 
    "getHoldGrantedEntitlements", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__getDictFromResponseList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__parseResponseData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, old, new, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestCodes, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_EntitlementsController__cache", 
    "_EntitlementsController__cacheWaitSync", 
    "_EntitlementsController__lastFailedEntitlements", 
    "_EntitlementsController__onResponse", 
    "_EntitlementsController__sendRequest", 
    "_EntitlementsController__webController", 
    "fini", 
    "forceUpdateCache", 
    "getBalanceEntitlementFromCache", 
    "getConsumedEntitlementFromCache", 
    "getGrantedEntitlementFromCache", 
    "isCacheInited", 
    "isCodesWasFailedInLastRequest", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "updateCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IEntitlementsController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__onResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_controller.EntitlementsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.forceUpdateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.getBalanceEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.getConsumedEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.getGrantedEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.isCacheInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.isCodesWasFailedInLastRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_controller.EntitlementsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.EntitlementsController.updateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_controller.IEntitlementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "forceUpdateCache", 
    "getBalanceEntitlementFromCache", 
    "getConsumedEntitlementFromCache", 
    "getGrantedEntitlementFromCache", 
    "isCacheInited", 
    "isCodesWasFailedInLastRequest", 
    "onCacheUpdated", 
    "updateCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IEntitlementsController.forceUpdateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IEntitlementsController.getBalanceEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IEntitlementsController.getConsumedEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IEntitlementsController.getGrantedEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IEntitlementsController.isCacheInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IEntitlementsController.isCodesWasFailedInLastRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_controller.IEntitlementsController.updateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.entitlements.entitlements_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_InventoryEntitlementsCtx__entitlementCodes", 
    "getEntitlementCodes", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getEntitlementCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.WebControllerStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_AVAILABLE", 
    "STATE_DISABLED", 
    "STATE_NOT_DEFINED", 
    "STATE_ROAMING", 
    "STATE_UNAVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.entitlements.entitlements_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.entitlements.entitlements_controller.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_controller.iterConsumers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.entitlements.entitlements_controller.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.entitlements.entitlements_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.entitlements.entitlements_controller.WebControllerStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.entitlements.entitlements_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.entitlements.entitlements_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlement (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.clear (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__getDictFromResponseList (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__parseResponseData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.update (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__updateData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlements (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlements (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlement (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlement (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlements (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getEntitlementCodes (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isCaching (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getRequestType (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **INHERITS** -> skeletons.gui.game_control.IEntitlementsController (Runtime class __bases__)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.forceUpdateCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__sendRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.fini (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.onLobbyInited (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.isCacheInited (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.updateCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__onResponse (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.EntitlementsController.onDisconnected (Runtime class dictionary)
- gui.entitlements.entitlements_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.entitlements.entitlements_controller.Event - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.Event.clear (Runtime class dictionary)
- gui.entitlements.entitlements_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.entitlements.entitlements_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.entitlements.entitlements_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.invalidate (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.addListener (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.stop (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.fini (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.login (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.removeListener (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getLimits (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_PROPERTY** -> gui.entitlements.entitlements_controller.IWebController.isStarted (Runtime property descriptor)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.start (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.init (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.changeState (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getStateID (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.entitlements.entitlements_controller.IEntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IEntitlementsController.forceUpdateCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IEntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IEntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IEntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IEntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IEntitlementsController.isCacheInited (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController - **DECLARES_METHOD** -> gui.entitlements.entitlements_controller.IEntitlementsController.updateCache (Runtime class dictionary)