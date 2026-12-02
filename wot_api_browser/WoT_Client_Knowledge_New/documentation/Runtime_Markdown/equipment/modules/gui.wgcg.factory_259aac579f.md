# gui.wgcg.factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.factory
- **Objects:** 52
- **Updated:** 2026-12-02 11:17:52

## Objects

### gui.wgcg.factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "FakeWebFactory", 
    "TOKEN_TYPE", 
    "TokenRequester", 
    "WebFactory", 
    "WebRequester", 
    "WgcgRequester", 
    "WgcgRequestsController", 
    "_WebFactory", 
    "_Wgcg", 
    "_webUrlFetcher", 
    "g_webFactory", 
    "getTokenRequester"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.factory.FakeWebFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "createTokenRequester", 
    "createWebRequester", 
    "createWgcgRequester", 
    "createWgcgRequestsController"
  ], 
  "bases": [
    "gui.wgcg.factory._WebFactory"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.factory.FakeWebFactory.createTokenRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.FakeWebFactory.createWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.FakeWebFactory.createWgcgRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webRequester)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.FakeWebFactory.createWgcgRequestsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webCtrl, clanRequester)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.factory.TOKEN_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWNS", 
    "SERVICE_NAMES", 
    "WGNI", 
    "WGNI_JWT", 
    "WOTB", 
    "WOTG", 
    "XMPPCS"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.wgcg.factory.TokenRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_TokenRequester__clearTimeoutCb", 
    "_TokenRequester__idsGen", 
    "_TokenRequester__onTimeout", 
    "_getRequester", 
    "_loadTimeout", 
    "_onTokenReceived", 
    "canAllowRequest", 
    "clear", 
    "getReqCoolDown", 
    "isInProcess", 
    "lastResponseDelta", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.TokenRequester._TokenRequester__clearTimeoutCb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Timers and Scheduling

### gui.wgcg.factory.TokenRequester._TokenRequester__onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Timers and Scheduling

### gui.wgcg.factory.TokenRequester._getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.TokenRequester._loadTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Timers and Scheduling

### gui.wgcg.factory.TokenRequester._onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.TokenRequester.canAllowRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.TokenRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.TokenRequester.getReqCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.TokenRequester.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.wgcg.factory.TokenRequester.lastResponseDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.TokenRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "createTokenRequester", 
    "createWebRequester", 
    "createWgcgRequester", 
    "createWgcgRequestsController"
  ], 
  "bases": [
    "gui.wgcg.factory._WebFactory"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.factory.WebFactory.createTokenRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebFactory.createWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebFactory.createWgcgRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webRequester)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebFactory.createWgcgRequestsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webCtrl, clanRequester)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.factory.WebRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "agate", 
    "available_data_sources", 
    "clan_supply", 
    "clans", 
    "craftmachine", 
    "create_requester", 
    "exporter", 
    "friends", 
    "get_alive_status", 
    "gifts", 
    "global_map", 
    "loadouts_assistant", 
    "login", 
    "logout", 
    "mapbox", 
    "promo_screens", 
    "ratings", 
    "rblb", 
    "server_replays", 
    "spa", 
    "strongholds", 
    "tournaments", 
    "uilogging", 
    "w2gt", 
    "wgelen", 
    "wgrms", 
    "wgsh", 
    "wot_shop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebRequester.create_requester

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebRequester.get_alive_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebRequester.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WebRequester.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WgcgRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_doCall", 
    "_getSenderMethod", 
    "doRequestEx"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WgcgRequester._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WgcgRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WgcgRequester._getSenderMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sender, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WgcgRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WgcgRequester.doRequestEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WgcgRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory.WgcgRequestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.factory.WgcgRequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WgcgRequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.wgcg.factory.WgcgRequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WgcgRequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.factory.WgcgRequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory.WgcgRequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.factory._WebFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "createTokenRequester", 
    "createWebRequester", 
    "createWgcgRequester", 
    "createWgcgRequestsController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.factory._WebFactory.createTokenRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory._WebFactory.createWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory._WebFactory.createWgcgRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webRequester)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.factory._WebFactory.createWgcgRequestsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webCtrl, clanRequester)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.factory._Wgcg

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "defaults", 
    "getAccessorType", 
    "getGateUrl", 
    "getLoginOnStart", 
    "isEnabled", 
    "isJwtEnabled"
  ], 
  "bases": [
    "helpers.server_settings._Wgcg"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.factory._Wgcg.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

**Additional Topics:** User Interface

### gui.wgcg.factory._Wgcg.getAccessorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

**Additional Topics:** User Interface

### gui.wgcg.factory._Wgcg.getGateUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

**Additional Topics:** User Interface

### gui.wgcg.factory._Wgcg.getLoginOnStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

**Additional Topics:** User Interface

### gui.wgcg.factory._Wgcg.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

**Additional Topics:** User Interface

### gui.wgcg.factory._Wgcg.isJwtEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

**Additional Topics:** User Interface

### gui.wgcg.factory._webUrlFetcher

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgcg.factory.g_webFactory

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.wgcg.factory.WebFactory"
}

**Additional Topics:** User Interface

### gui.wgcg.factory.getTokenRequester

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

## Relationships

- gui.wgcg.factory._WebFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.factory._WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory._WebFactory.createWgcgRequester (Runtime class dictionary)
- gui.wgcg.factory._WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory._WebFactory.createWgcgRequestsController (Runtime class dictionary)
- gui.wgcg.factory._WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory._WebFactory.createWebRequester (Runtime class dictionary)
- gui.wgcg.factory._WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory._WebFactory.createTokenRequester (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester._getRequester (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester.getReqCoolDown (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester.isInProcess (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester._TokenRequester__onTimeout (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester.clear (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester.request (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester.canAllowRequest (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester._TokenRequester__clearTimeoutCb (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester._onTokenReceived (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester._loadTimeout (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester - **DECLARES_METHOD** -> gui.wgcg.factory.TokenRequester.lastResponseDelta (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequestsController - **INHERITS** -> gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.wgcg.factory.WgcgRequestsController - **DECLARES_METHOD** -> gui.wgcg.factory.WgcgRequestsController.fini (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequestsController - **DECLARES_METHOD** -> gui.wgcg.factory.WgcgRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequestsController - **DECLARES_METHOD** -> gui.wgcg.factory.WgcgRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.wgcg.factory.WebFactory - **INHERITS** -> gui.wgcg.factory._WebFactory (Runtime class __bases__)
- gui.wgcg.factory.WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.WebFactory.createWgcgRequester (Runtime class dictionary)
- gui.wgcg.factory.WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.WebFactory.createWgcgRequestsController (Runtime class dictionary)
- gui.wgcg.factory.WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.WebFactory.createWebRequester (Runtime class dictionary)
- gui.wgcg.factory.WebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.WebFactory.createTokenRequester (Runtime class dictionary)
- gui.wgcg.factory.WebRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.factory.WebRequester - **DECLARES_METHOD** -> gui.wgcg.factory.WebRequester.create_requester (Runtime class dictionary)
- gui.wgcg.factory.WebRequester - **DECLARES_METHOD** -> gui.wgcg.factory.WebRequester.logout (Runtime class dictionary)
- gui.wgcg.factory.WebRequester - **DECLARES_METHOD** -> gui.wgcg.factory.WebRequester.get_alive_status (Runtime class dictionary)
- gui.wgcg.factory.WebRequester - **DECLARES_METHOD** -> gui.wgcg.factory.WebRequester.login (Runtime class dictionary)
- gui.wgcg.factory - **EXPOSES_RUNTIME_INSTANCE** -> gui.wgcg.factory.WebFactory (Instance found in module global namespace)
- gui.wgcg.factory.FakeWebFactory - **INHERITS** -> gui.wgcg.factory._WebFactory (Runtime class __bases__)
- gui.wgcg.factory.FakeWebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.FakeWebFactory.createWgcgRequester (Runtime class dictionary)
- gui.wgcg.factory.FakeWebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.FakeWebFactory.createWgcgRequestsController (Runtime class dictionary)
- gui.wgcg.factory.FakeWebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.FakeWebFactory.createWebRequester (Runtime class dictionary)
- gui.wgcg.factory.FakeWebFactory - **DECLARES_METHOD** -> gui.wgcg.factory.FakeWebFactory.createTokenRequester (Runtime class dictionary)
- gui.wgcg.factory._Wgcg - **INHERITS** -> helpers.server_settings._Wgcg (Runtime class __bases__)
- gui.wgcg.factory._Wgcg - **DECLARES_METHOD** -> gui.wgcg.factory._Wgcg.isJwtEnabled (Runtime class dictionary)
- gui.wgcg.factory._Wgcg - **DECLARES_METHOD** -> gui.wgcg.factory._Wgcg.isEnabled (Runtime class dictionary)
- gui.wgcg.factory._Wgcg - **DECLARES_METHOD** -> gui.wgcg.factory._Wgcg.getLoginOnStart (Runtime class dictionary)
- gui.wgcg.factory._Wgcg - **DECLARES_METHOD** -> gui.wgcg.factory._Wgcg.getGateUrl (Runtime class dictionary)
- gui.wgcg.factory._Wgcg - **DECLARES_METHOD** -> gui.wgcg.factory._Wgcg.defaults (Runtime class dictionary)
- gui.wgcg.factory._Wgcg - **DECLARES_METHOD** -> gui.wgcg.factory._Wgcg.getAccessorType (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor (Runtime class __bases__)
- gui.wgcg.factory.WgcgRequester - **DECLARES_METHOD** -> gui.wgcg.factory.WgcgRequester._doCall (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequester - **DECLARES_METHOD** -> gui.wgcg.factory.WgcgRequester._getSenderMethod (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequester - **DECLARES_METHOD** -> gui.wgcg.factory.WgcgRequester.doRequestEx (Runtime class dictionary)
- gui.wgcg.factory - **IMPORTS** -> BigWorld (Runtime module namespace reference)