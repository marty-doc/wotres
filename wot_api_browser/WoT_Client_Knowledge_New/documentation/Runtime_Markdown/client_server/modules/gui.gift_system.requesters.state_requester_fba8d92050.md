# gui.gift_system.requesters.state_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.gift_system.requesters.state_requester
- **Objects:** 53
- **Updated:** 2026-12-02 11:05:51

## Objects

### gui.gift_system.requesters.state_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/requesters/state_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GiftSystemBaseRequester", 
    "GiftSystemStateCtx", 
    "GiftSystemWebStateRequester", 
    "IWebController", 
    "ONE_MINUTE", 
    "_WGCG_AVAILABILITY", 
    "_WGGG_AVAILABILITY", 
    "adisp_async", 
    "adisp_process", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GiftSystemBaseRequester__callbackID", 
    "_GiftSystemBaseRequester__invoke", 
    "_GiftSystemBaseRequester__isProcessing", 
    "_GiftSystemBaseRequester__readyCallback", 
    "_GiftSystemBaseRequester__reqEventIds", 
    "_doExternalRequest", 
    "_getInvokeDelay", 
    "destroy", 
    "isProcessing", 
    "request", 
    "stop"
  ], 
  "bases": [
    "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._getInvokeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getReqEventIds", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getReqEventIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._getInvokeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.IWebController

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

### gui.gift_system.requesters.state_requester.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.gift_system.requesters.state_requester.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.gift_system.requesters.state_requester.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.gift_system.requesters.state_requester.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.gift_system.requesters.state_requester.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.gift_system.requesters.state_requester.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.gift_system.requesters.state_requester.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.state_requester.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.gift_system.requesters.state_requester.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester._WGCG_AVAILABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester._WGGG_AVAILABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.state_requester.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **INHERITS** -> gui.gift_system.requesters.base_requester.IGiftSystemRequester (Runtime class __bases__)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.request (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.stop (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.isProcessing (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.destroy (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._doExternalRequest (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._getInvokeDelay (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester - **INHERITS** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester (Runtime class __bases__)
- gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._getInvokeDelay (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._doExternalRequest (Runtime class dictionary)
- gui.gift_system.requesters.state_requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isClanSyncRequired (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getReqEventIds (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isCaching (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getRequestType (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDataObj (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDefDataObj (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.invalidate (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.addListener (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.requestUsers (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.stop (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.fini (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.sendRequest (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.login (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.removeListener (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getLimits (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.isAvailable (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_PROPERTY** -> gui.gift_system.requesters.state_requester.IWebController.isStarted (Runtime property descriptor)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.start (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.init (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.changeState (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getStateID (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.isEnabled (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController - **DECLARES_METHOD** -> gui.gift_system.requesters.state_requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)