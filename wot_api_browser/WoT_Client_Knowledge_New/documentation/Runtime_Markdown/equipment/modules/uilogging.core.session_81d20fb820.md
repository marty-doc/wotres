# uilogging.core.session

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.core.session
- **Objects:** 72
- **Updated:** 2026-12-02 11:23:12

## Objects

### uilogging.core.session

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/core/session.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AsyncReturn", 
    "DEFAULT_LOGGER_NAME", 
    "IWebController", 
    "LOGS_MAX_COUNT_PER_SEND", 
    "LOG_RECORD_MAX_PROPERTIES_COUNT", 
    "MAX_SESSION_GET_RETRIES", 
    "MIN_SESSION_LIFE_TIME", 
    "REQUEST_SESSION_TIMEOUT", 
    "RETRY_REQUEST_SESSION_DELAY", 
    "SequenceIDGenerator", 
    "Session", 
    "SessionData", 
    "SoftException", 
    "UILoggingSessionCtx", 
    "WaitingSessionData", 
    "absolute_import", 
    "adisp", 
    "dependency", 
    "getWithContext", 
    "time_utils", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### uilogging.core.session.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.IWebController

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

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Logging and Diagnostics

### uilogging.core.session.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Logging and Diagnostics, Missions and Objectives

### uilogging.core.session.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics, Security and Validation

### uilogging.core.session.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Logging and Diagnostics

### uilogging.core.session.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Logging and Diagnostics, Missions and Objectives

### uilogging.core.session.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Logging and Diagnostics, Missions and Objectives

### uilogging.core.session.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Entities and Components, Logging and Diagnostics

### uilogging.core.session.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Logging and Diagnostics

### uilogging.core.session.LOGS_MAX_COUNT_PER_SEND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.LOG_RECORD_MAX_PROPERTIES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.MAX_SESSION_GET_RETRIES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.MIN_SESSION_LIFE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.REQUEST_SESSION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

96.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives, Timers and Scheduling

### uilogging.core.session.RETRY_REQUEST_SESSION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives, Timers and Scheduling

### uilogging.core.session.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.SequenceIDGenerator"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SequenceIDGenerator"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.SequenceIDGenerator"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.SequenceIDGenerator"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SequenceIDGenerator"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_clear", 
    "_getSessionData", 
    "_isInitialized", 
    "_update", 
    "destroy", 
    "get", 
    "remove", 
    "request", 
    "update", 
    "webController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session._getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session._isInitialized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Damage and Destruction, Logging and Diagnostics

### uilogging.core.session.Session.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.Session.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives

### uilogging.core.session.Session.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.Session"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SessionData__auth", 
    "_SessionData__id", 
    "_SessionData__logging", 
    "expiration", 
    "id", 
    "isExpired", 
    "isValid", 
    "lifetime", 
    "maxLogPropertiesCount", 
    "maxLogsCount", 
    "token", 
    "url", 
    "verifyLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.expiration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.isExpired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.lifetime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.maxLogPropertiesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.maxLogsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SessionData.verifyLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, log)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.SessionData"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.UILoggingSessionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.UILoggingSessionCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.UILoggingSessionCtx"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives

### uilogging.core.session.UILoggingSessionCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.UILoggingSessionCtx"
}

**Additional Topics:** Logging and Diagnostics, Security and Validation

### uilogging.core.session.UILoggingSessionCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.UILoggingSessionCtx"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.UILoggingSessionCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.session.UILoggingSessionCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Logging and Diagnostics

### uilogging.core.session.WaitingSessionData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.session.getWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

## Relationships

- uilogging.core.session.UILoggingSessionCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- uilogging.core.session.UILoggingSessionCtx - **DECLARES_METHOD** -> uilogging.core.session.UILoggingSessionCtx.getRequestType (Runtime class dictionary)
- uilogging.core.session.UILoggingSessionCtx - **DECLARES_METHOD** -> uilogging.core.session.UILoggingSessionCtx.isAuthorizationRequired (Runtime class dictionary)
- uilogging.core.session.UILoggingSessionCtx - **DECLARES_METHOD** -> uilogging.core.session.UILoggingSessionCtx.isClanSyncRequired (Runtime class dictionary)
- uilogging.core.session.UILoggingSessionCtx - **DECLARES_METHOD** -> uilogging.core.session.UILoggingSessionCtx.isCaching (Runtime class dictionary)
- uilogging.core.session.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- uilogging.core.session.SessionData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.maxLogsCount (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.url (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.isValid (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_METHOD** -> uilogging.core.session.SessionData.verifyLog (Runtime class dictionary)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.token (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.maxLogPropertiesCount (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.lifetime (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.isExpired (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.id (Runtime property descriptor)
- uilogging.core.session.SessionData - **DECLARES_PROPERTY** -> uilogging.core.session.SessionData.expiration (Runtime property descriptor)
- uilogging.core.session.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.invalidate (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.addListener (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getAccountProfile (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.requestUsers (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getClanCommonData (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.stop (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getClanDbID (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.isLoggedOn (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.fini (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.sendRequest (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.login (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.removeListener (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getLimits (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.isAvailable (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getClanDossier (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.resyncLogin (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getWebRequester (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_PROPERTY** -> uilogging.core.session.IWebController.isStarted (Runtime property descriptor)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.start (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.init (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.changeState (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getStateID (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.onStateUpdated (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.getAccessTokenData (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.isEnabled (Runtime class dictionary)
- uilogging.core.session.IWebController - **DECLARES_METHOD** -> uilogging.core.session.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- uilogging.core.session - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- uilogging.core.session - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.core.session.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.session.SequenceIDGenerator - **DECLARES_PROPERTY** -> uilogging.core.session.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- uilogging.core.session.SequenceIDGenerator - **DECLARES_METHOD** -> uilogging.core.session.SequenceIDGenerator.max (Runtime class dictionary)
- uilogging.core.session.SequenceIDGenerator - **DECLARES_METHOD** -> uilogging.core.session.SequenceIDGenerator.clear (Runtime class dictionary)
- uilogging.core.session.SequenceIDGenerator - **DECLARES_METHOD** -> uilogging.core.session.SequenceIDGenerator.next (Runtime class dictionary)
- uilogging.core.session.SequenceIDGenerator - **DECLARES_PROPERTY** -> uilogging.core.session.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- uilogging.core.session.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- uilogging.core.session - **IMPORTS** -> adisp (Runtime module namespace reference)
- uilogging.core.session - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.core.session.Session - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session._update (Runtime class dictionary)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session.get (Runtime class dictionary)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session._clear (Runtime class dictionary)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session.request (Runtime class dictionary)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session.update (Runtime class dictionary)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session.remove (Runtime class dictionary)
- uilogging.core.session.Session - **DECLARES_PROPERTY** -> uilogging.core.session.Session._isInitialized (Runtime property descriptor)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session.destroy (Runtime class dictionary)
- uilogging.core.session.Session - **DECLARES_METHOD** -> uilogging.core.session.Session._getSessionData (Runtime class dictionary)
- uilogging.core.session - **IMPORTS** -> wg_async (Runtime module namespace reference)
- uilogging.core.session.WaitingSessionData - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)