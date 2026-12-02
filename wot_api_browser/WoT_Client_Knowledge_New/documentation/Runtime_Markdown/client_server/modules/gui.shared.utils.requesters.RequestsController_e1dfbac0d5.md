# gui.shared.utils.requesters.RequestsController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.RequestsController
- **Objects:** 44
- **Updated:** 2026-12-02 11:17:27

## Objects

### gui.shared.utils.requesters.RequestsController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/RequestsController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager", 
    "RequestSingulizer", 
    "RequestsController", 
    "_NoCooldownsManager", 
    "absolute_import", 
    "partial", 
    "safeCancelCallback"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.shared.utils.requesters.RequestsController.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.REQUEST_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.adjust

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCommonCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCoolDownMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.process

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestSingulizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "processResult", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestSingulizer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestSingulizer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestSingulizer.processResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestSingulizer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestSingulizer.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestSingulizer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_RequestsController__callbackWrapper", 
    "_RequestsController__clearDelayedRequest", 
    "_RequestsController__clearWaiters", 
    "_RequestsController__doNextRequest", 
    "_RequestsController__doRequestError", 
    "_RequestsController__loadDelayedRequest", 
    "_RequestsController__onTimeout", 
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "getCooldownTime", 
    "hasHandler", 
    "isInCooldown", 
    "isProcessing", 
    "request", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__callbackWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, cooldown, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearDelayedRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearWaiters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doNextRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doRequestError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__loadDelayedRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, ctx, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cb, requestType, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.requesters.RequestsController.RequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController.hasHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.requesters.RequestsController.RequestsController.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.RequestsController.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController._NoCooldownsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController._NoCooldownsManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController._NoCooldownsManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController._NoCooldownsManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RequestsController._NoCooldownsManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.partial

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RequestsController.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.shared.utils.requesters.RequestsController.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController._NoCooldownsManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController._NoCooldownsManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController._NoCooldownsManager.getDefaultCoolDown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController._NoCooldownsManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController._NoCooldownsManager.lookupName (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.reset (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.validate (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.process (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.REQUEST_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.RequestsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doRequestError (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController.getCooldownTime (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController.hasHandler (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController.fini (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController.isProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doNextRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__onTimeout (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController.isInCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController.request (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__loadDelayedRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__callbackWrapper (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearWaiters (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearDelayedRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestSingulizer.processResult (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestSingulizer.clear (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer - **DECLARES_METHOD** -> gui.shared.utils.requesters.RequestsController.RequestSingulizer.register (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController - **IMPORTS** -> BigWorld (Runtime module namespace reference)