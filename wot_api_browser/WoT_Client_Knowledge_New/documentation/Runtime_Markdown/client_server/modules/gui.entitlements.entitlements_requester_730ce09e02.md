# gui.entitlements.entitlements_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.entitlements.entitlements_requester
- **Objects:** 65
- **Updated:** 2026-12-02 11:05:00

## Objects

### gui.entitlements.entitlements_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/entitlements/entitlements_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AgateGetInventoryEntitlementsCtx", 
    "CallbackDelayer", 
    "EntitlementsRequester", 
    "IWebController", 
    "_EntitlementsRequest", 
    "_logger", 
    "adisp_process", 
    "copy", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AgateGetInventoryEntitlementsCtx__entitlementsFilter", 
    "_AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues", 
    "_FilterKeys", 
    "_FilterOperators", 
    "createFilterByCodes", 
    "createFilterByTags", 
    "getEntitlementsFilter", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._FilterKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._FilterOperators

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_requester.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.EntitlementsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EntitlementsRequester__findRequest", 
    "_EntitlementsRequester__onRequestDone", 
    "clear", 
    "requestByCodes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__findRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__onRequestDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.EntitlementsRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.EntitlementsRequester.requestByCodes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_requester.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_requester.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_requester.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_requester.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_requester.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.entitlements.entitlements_requester.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.entitlements.entitlements_requester._EntitlementsRequest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EntitlementsRequest__DEFAULT_RETRY_TIMES", 
    "_EntitlementsRequest__clear", 
    "_EntitlementsRequest__formatResult", 
    "_EntitlementsRequest__getDelayer", 
    "_EntitlementsRequest__getNextRetryTime", 
    "_EntitlementsRequest__sendResult", 
    "_EntitlementsRequest__skipRetry", 
    "_EntitlementsRequest__web", 
    "addCallback", 
    "clear", 
    "hasSameContext", 
    "send"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__formatResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getNextRetryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__sendResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__skipRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest.addCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest.hasSameContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.entitlements.entitlements_requester._EntitlementsRequest.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.entitlements.entitlements_requester._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.entitlements.entitlements_requester.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.entitlements.entitlements_requester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.entitlements.entitlements_requester.EntitlementsRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_requester.EntitlementsRequester - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__onRequestDone (Runtime class dictionary)
- gui.entitlements.entitlements_requester.EntitlementsRequester - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.EntitlementsRequester.requestByCodes (Runtime class dictionary)
- gui.entitlements.entitlements_requester.EntitlementsRequester - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.EntitlementsRequester.clear (Runtime class dictionary)
- gui.entitlements.entitlements_requester.EntitlementsRequester - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__findRequest (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.invalidate (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.addListener (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.requestUsers (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.stop (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.fini (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.sendRequest (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.login (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.removeListener (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getLimits (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.isAvailable (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_PROPERTY** -> gui.entitlements.entitlements_requester.IWebController.isStarted (Runtime property descriptor)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.start (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.init (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.changeState (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getStateID (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.isEnabled (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByCodes (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._FilterKeys (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getRequestType (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isCaching (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByTags (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._FilterOperators (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.entitlements.entitlements_requester.CallbackDelayer - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.CallbackDelayer.destroy (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.entitlements.entitlements_requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__clear (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest.hasSameContext (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest.clear (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest.send (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__formatResult (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getDelayer (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__skipRetry (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__sendResult (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getNextRetryTime (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest - **DECLARES_METHOD** -> gui.entitlements.entitlements_requester._EntitlementsRequest.addCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.entitlements.entitlements_requester - **IMPORTS** -> copy (Runtime module namespace reference)