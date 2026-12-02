# gui.shared.utils.requesters.abstract

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.abstract
- **Objects:** 102
- **Updated:** 2026-12-02 11:17:29

## Objects

### gui.shared.utils.requesters.abstract

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/abstract.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AbstractRequester", 
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "ClientRequestsByIDProcessor", 
    "DataRequestCtx", 
    "DataRequestsByIDProcessor", 
    "Int32IDGenerator", 
    "RES_FAILURE", 
    "RES_SUCCESS", 
    "ReprInjector", 
    "RequestCtx", 
    "RequestsByIDProcessor", 
    "Response", 
    "Waiting", 
    "_Response", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "code2str", 
    "isCodeValid", 
    "isPlayerAccount", 
    "logging", 
    "namedtuple", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "_requestCache", 
    "_response", 
    "clear", 
    "isSynced", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.AbstractRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractRequester._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractRequester.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_doCall", 
    "_makeResponse", 
    "fini", 
    "getSender"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._makeResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.getSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.DataRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "stopProcessing"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.DataRequestCtx.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doCall", 
    "_onResponseReceived"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.Int32IDGenerator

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Int32IDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract.Int32IDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Int32IDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Int32IDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RES_FAILURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RES_SUCCESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.getWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.setWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.RequestCtx.startProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestCtx.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._doCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._getSenderMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sender, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._makeResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendNextRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, chain, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._startProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChainEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.getSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopWithFailure

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.abstract.Response

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Response.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Response.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Response.getExtraCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.abstract.Response.getHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Response.getTxtString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Response.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Response(code, txtStr, data, extraCode, headers)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "code", 
    "data", 
    "extraCode", 
    "headers", 
    "txtStr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Response object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Response object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response.code

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response.extraCode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response.headers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._Response.txtStr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract._logger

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

### gui.shared.utils.requesters.abstract.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.code2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.isCodeValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.abstract.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.abstract.RequestCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.clear (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.getRequestType (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.isProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.getCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestCtx.startProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response - **INHERITS** -> gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Response.isSuccess (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Response.getExtraCode (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Response.getTxtString (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Response.getCode (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Response.getHeaders (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Response.getData (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.ReprInjector - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.ReprInjector.simple (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ReprInjector - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.ReprInjector.withParent (Runtime class dictionary)
- gui.shared.utils.requesters.abstract - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.abstract.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.isOpened (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.rollback (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.show (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.snapshort (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.close (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.hide (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.resume (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.isVisible (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.suspend (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChainEx (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRawRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.fini (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._getSenderMethod (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChain (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendNextRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestEx (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._startProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.init (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopWithFailure (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract._Response - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.abstract._Response.code (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract._Response._make (Runtime class dictionary)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract._Response._replace (Runtime class dictionary)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract._Response._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.abstract._Response.txtStr (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.abstract._Response.data (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.abstract._Response.extraCode (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.abstract._Response.headers (Runtime property descriptor)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Int32IDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.Int32IDGenerator - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.abstract.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.shared.utils.requesters.abstract.Int32IDGenerator - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.Int32IDGenerator.next (Runtime class dictionary)
- gui.shared.utils.requesters.abstract - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.fini (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.AbstractRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractRequester.request (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractRequester.isSynced (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.AbstractRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.DataRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.DataRequestCtx - **DECLARES_METHOD** -> gui.shared.utils.requesters.abstract.DataRequestCtx.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract - **IMPORTS** -> BigWorld (Runtime module namespace reference)