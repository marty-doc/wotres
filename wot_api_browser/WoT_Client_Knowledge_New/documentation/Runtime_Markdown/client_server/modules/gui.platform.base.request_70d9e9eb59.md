# gui.platform.base.request

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.platform.base.request
- **Objects:** 77
- **Updated:** 2026-12-02 11:14:52

## Objects

### gui.platform.base.request

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/request.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ACCEPTED_HTTP_CODES", 
    "AsyncReturn", 
    "BigWorld", 
    "CURRENT_REALM", 
    "ContentType", 
    "Enum", 
    "IWebController", 
    "POLLING_PERIOD", 
    "POLLING_REQUEST_TIMEOUT", 
    "Params", 
    "PlatformResponse", 
    "REQUEST_TIMEOUT", 
    "Request", 
    "SOLVE_POW_TIMEOUT", 
    "WG_GAMES", 
    "_solvePow", 
    "_urlFetcher", 
    "adisp", 
    "copy", 
    "dependency", 
    "getClientVersion", 
    "hashlib", 
    "httplib", 
    "json", 
    "logger", 
    "noexceptReturn", 
    "partial", 
    "soft_exception", 
    "typing", 
    "urllib", 
    "urlparse", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.AsyncReturn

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.ContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FORM_DATA", 
    "FORM_URLENCODED", 
    "JSON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.ContentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.ContentType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.IWebController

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

### gui.platform.base.request.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.platform.base.request.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.platform.base.request.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.platform.base.request.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.platform.base.request.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.platform.base.request.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.platform.base.request.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.platform.base.request.POLLING_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.POLLING_REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Params

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_addHost", 
    "_prepareHeaders", 
    "_prepareUrl", 
    "addUserAgentHeader", 
    "auth", 
    "encodePostData", 
    "getHash", 
    "headers", 
    "method", 
    "postData", 
    "proofOfWorkURL", 
    "queryParams", 
    "response", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Params._addHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Params._prepareHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Params._prepareUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Params.encodePostData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Params.getHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Params.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_create", 
    "_isError", 
    "createAuthorizationError", 
    "createError", 
    "createHttpError", 
    "createPowNotSolved", 
    "createRequestCanceled", 
    "createRequestDestroyed", 
    "createRequestTimeout", 
    "createServiceDisabled", 
    "createServiceNotStarted", 
    "createSuccess", 
    "createUnexpectedError", 
    "getData", 
    "isCreated"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse._create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse._isError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorType, *errorNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createAuthorizationError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createHttpError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createPowNotSolved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createRequestCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createRequestDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.request.PlatformResponse.createRequestTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createServiceDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createServiceNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createSuccess

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.createUnexpectedError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.PlatformResponse.isCreated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.request.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Request

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Request__loadResponse", 
    "_fetchUrl", 
    "_getAccessTokenData", 
    "_logger", 
    "_pollResponseCallback", 
    "_solvePoW", 
    "cancel", 
    "isCanceled", 
    "params", 
    "requestId", 
    "send", 
    "webCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Request._Request__loadResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Request._fetchUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Request._getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Request._pollResponseCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Request"
}

### gui.platform.base.request.Request._solvePoW

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Request.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.Request.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.request.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.SOLVE_POW_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.WG_GAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request._solvePow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (version, complexity, timestamp, resource, extension, randomString, timeout, callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request._urlFetcher

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.getClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.noexceptReturn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (returnOnExcept)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.request.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.platform.base.request.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.invalidate (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.addListener (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.stop (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.fini (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.login (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.removeListener (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getLimits (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_PROPERTY** -> gui.platform.base.request.IWebController.isStarted (Runtime property descriptor)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.start (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.init (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.changeState (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getStateID (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.base.request.IWebController - **DECLARES_METHOD** -> gui.platform.base.request.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.base.request.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.base.request - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.base.request.Request - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.Request - **DECLARES_METHOD** -> gui.platform.base.request.Request._solvePoW (Runtime class dictionary)
- gui.platform.base.request.Request - **DECLARES_METHOD** -> gui.platform.base.request.Request._pollResponseCallback (Runtime class dictionary)
- gui.platform.base.request.Request - **DECLARES_METHOD** -> gui.platform.base.request.Request.send (Runtime class dictionary)
- gui.platform.base.request.Request - **DECLARES_METHOD** -> gui.platform.base.request.Request._Request__loadResponse (Runtime class dictionary)
- gui.platform.base.request.Request - **DECLARES_METHOD** -> gui.platform.base.request.Request.cancel (Runtime class dictionary)
- gui.platform.base.request.Request - **DECLARES_METHOD** -> gui.platform.base.request.Request._fetchUrl (Runtime class dictionary)
- gui.platform.base.request.Request - **DECLARES_METHOD** -> gui.platform.base.request.Request._getAccessTokenData (Runtime class dictionary)
- gui.platform.base.request - **IMPORTS** -> httplib (Runtime module namespace reference)
- gui.platform.base.request.Params - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.Params - **DECLARES_METHOD** -> gui.platform.base.request.Params._addHost (Runtime class dictionary)
- gui.platform.base.request.Params - **DECLARES_METHOD** -> gui.platform.base.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.base.request.Params - **DECLARES_METHOD** -> gui.platform.base.request.Params.response (Runtime class dictionary)
- gui.platform.base.request.Params - **DECLARES_METHOD** -> gui.platform.base.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.base.request.Params - **DECLARES_METHOD** -> gui.platform.base.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.base.request.Params - **DECLARES_METHOD** -> gui.platform.base.request.Params.getHash (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **INHERITS** -> gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse._create (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createServiceDisabled (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createServiceNotStarted (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_PROPERTY** -> gui.platform.base.request.PlatformResponse.isCreated (Runtime property descriptor)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse._isError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createAuthorizationError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createRequestTimeout (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createHttpError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createSuccess (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createRequestCanceled (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createUnexpectedError (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createRequestDestroyed (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.getData (Runtime class dictionary)
- gui.platform.base.request.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.request.PlatformResponse.createPowNotSolved (Runtime class dictionary)
- gui.platform.base.request - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> soft_exception (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> hashlib (Runtime module namespace reference)
- gui.platform.base.request.ContentType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.platform.base.request.ContentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.base.request.ContentType - **DECLARES_METHOD** -> gui.platform.base.request.ContentType._member_type_ (Runtime class dictionary)
- gui.platform.base.request - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.base.request.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.request.Enum - **DECLARES_METHOD** -> gui.platform.base.request.Enum._member_type_ (Runtime class dictionary)
- gui.platform.base.request.Enum - **DECLARES_METHOD** -> gui.platform.base.request.Enum._convert (Runtime class dictionary)
- gui.platform.base.request - **IMPORTS** -> json (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> urllib (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> urlparse (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.base.request - **IMPORTS** -> gui.platform.base.logger (Runtime module namespace reference)