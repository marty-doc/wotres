# gui.battle_control.requests.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.requests.controller
- **Objects:** 73
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.requests.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/requests/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AVATAR_REQUEST_TYPE", 
    "AccountCommands", 
    "AvatarRequestsController", 
    "BigWorld", 
    "DEFAULT_COOLDOWN", 
    "Int32IDGenerator", 
    "LOG_WARNING", 
    "MessengerEntry", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager", 
    "RequestsByIDProcessor", 
    "RequestsController", 
    "_AvatarCooldownManager", 
    "_AvatarRequester", 
    "absolute_import", 
    "g_settings", 
    "i18n", 
    "namedtuple"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.AVATAR_REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SEND_INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.AvatarRequestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "sendInvites"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.AvatarRequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.requests.controller.AvatarRequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.AvatarRequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.AvatarRequestsController.sendInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.DEFAULT_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.Int32IDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.Int32IDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.requests.controller.Int32IDGenerator"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.Int32IDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.Int32IDGenerator"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.REQUEST_SCOPE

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.adjust

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.requests.controller.RequestCooldownManager.getCommonCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.getCoolDownMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.process

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestCooldownManager.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_doCall", 
    "_getSenderMethod", 
    "_makeResponse", 
    "_onResponseReceived", 
    "_sendNextRequest", 
    "_sendRequest", 
    "_startProcessing", 
    "_stopProcessing", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "doRequestChainEx", 
    "doRequestEx", 
    "fini", 
    "getSender", 
    "init", 
    "stopProcessing", 
    "stopWithFailure"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._getSenderMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sender, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._makeResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._sendNextRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, chain, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._startProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor._stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChainEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.getSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsByIDProcessor.stopWithFailure

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController._RequestsController__callbackWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, cooldown, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.requests.controller.RequestsController._RequestsController__clearDelayedRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController._RequestsController__clearWaiters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController._RequestsController__doNextRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController._RequestsController__doRequestError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController._RequestsController__loadDelayedRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, ctx, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController._RequestsController__onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cb, requestType, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.requests.controller.RequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController.hasHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.requests.controller.RequestsController.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.RequestsController.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_showSysMessage", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller._AvatarCooldownManager"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller._AvatarCooldownManager"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller._AvatarCooldownManager"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Response", 
    "_doCall", 
    "_makeResponse", 
    "getSender"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarRequester._Response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller._AvatarRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarRequester._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller._AvatarRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarRequester._makeResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller._AvatarRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller._AvatarRequester.getSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.controller._AvatarRequester"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.requests.controller.Int32IDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.Int32IDGenerator - **DECLARES_PROPERTY** -> gui.battle_control.requests.controller.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.battle_control.requests.controller.Int32IDGenerator - **DECLARES_METHOD** -> gui.battle_control.requests.controller.Int32IDGenerator.next (Runtime class dictionary)
- gui.battle_control.requests.controller.AVATAR_REQUEST_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.requests.controller.RequestsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._RequestsController__doRequestError (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController.getCooldownTime (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController.hasHandler (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController.fini (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController.isProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController.stopProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._RequestsController__doNextRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._RequestsController__onTimeout (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController.isInCooldown (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController.request (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._RequestsController__loadDelayedRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._RequestsController__callbackWrapper (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._RequestsController__clearWaiters (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsController._RequestsController__clearDelayedRequest (Runtime class dictionary)
- gui.battle_control.requests.controller - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.battle_control.requests.controller.RequestCooldownManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.reset (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.validate (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.process (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.battle_control.requests.controller.REQUEST_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller._AvatarRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.battle_control.requests.controller._AvatarRequester - **DECLARES_METHOD** -> gui.battle_control.requests.controller._AvatarRequester._makeResponse (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarRequester - **DECLARES_METHOD** -> gui.battle_control.requests.controller._AvatarRequester._doCall (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarRequester - **DECLARES_METHOD** -> gui.battle_control.requests.controller._AvatarRequester.getSender (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarRequester - **DECLARES_METHOD** -> gui.battle_control.requests.controller._AvatarRequester._Response (Runtime class dictionary)
- gui.battle_control.requests.controller - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.battle_control.requests.controller._AvatarCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.battle_control.requests.controller._AvatarCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller._AvatarCooldownManager._showSysMessage (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller._AvatarCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarCooldownManager - **DECLARES_METHOD** -> gui.battle_control.requests.controller._AvatarCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController - **INHERITS** -> gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.battle_control.requests.controller.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.AvatarRequestsController.fini (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.AvatarRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.AvatarRequestsController.sendInvites (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.controller.AvatarRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChainEx (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.doRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.doRawRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.fini (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._sendRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._getSenderMethod (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChain (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._sendNextRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestEx (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._stopProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._startProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.init (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.stopWithFailure (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.battle_control.requests.controller.RequestsByIDProcessor.stopProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_control.requests.controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)