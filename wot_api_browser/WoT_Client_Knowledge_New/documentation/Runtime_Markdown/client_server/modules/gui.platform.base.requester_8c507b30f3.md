# gui.platform.base.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.platform.base.requester
- **Objects:** 41
- **Updated:** 2026-12-02 11:14:52

## Objects

### gui.platform.base.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AsyncReturn", 
    "Pending", 
    "PlatformRequester", 
    "REQUEST_TIMEOUT", 
    "Request", 
    "SequenceIDGenerator", 
    "Waiting", 
    "logger", 
    "sys", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.AsyncReturn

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

### gui.platform.base.requester.Pending

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_event", 
    "_logger", 
    "_request", 
    "_response", 
    "release", 
    "requestId", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Pending.release

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Pending"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Pending.requestId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.requester.Pending"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Pending.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Pending"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.PlatformRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.PlatformRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.PlatformRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.PlatformRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.PlatformRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Request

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

### gui.platform.base.requester.Request._Request__loadResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Request._fetchUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Request._getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Request._pollResponseCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Request"
}

### gui.platform.base.requester.Request._solvePoW

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Request.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Request.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Request"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.SequenceIDGenerator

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.requester.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.platform.base.requester.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.requester.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.requester.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.platform.base.requester.PlatformRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.PlatformRequester - **DECLARES_METHOD** -> gui.platform.base.requester.PlatformRequester.clear (Runtime class dictionary)
- gui.platform.base.requester.PlatformRequester - **DECLARES_METHOD** -> gui.platform.base.requester.PlatformRequester.request (Runtime class dictionary)
- gui.platform.base.requester.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.base.requester - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.base.requester.Request - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.Request - **DECLARES_METHOD** -> gui.platform.base.requester.Request._solvePoW (Runtime class dictionary)
- gui.platform.base.requester.Request - **DECLARES_METHOD** -> gui.platform.base.requester.Request._pollResponseCallback (Runtime class dictionary)
- gui.platform.base.requester.Request - **DECLARES_METHOD** -> gui.platform.base.requester.Request.send (Runtime class dictionary)
- gui.platform.base.requester.Request - **DECLARES_METHOD** -> gui.platform.base.requester.Request._Request__loadResponse (Runtime class dictionary)
- gui.platform.base.requester.Request - **DECLARES_METHOD** -> gui.platform.base.requester.Request.cancel (Runtime class dictionary)
- gui.platform.base.requester.Request - **DECLARES_METHOD** -> gui.platform.base.requester.Request._fetchUrl (Runtime class dictionary)
- gui.platform.base.requester.Request - **DECLARES_METHOD** -> gui.platform.base.requester.Request._getAccessTokenData (Runtime class dictionary)
- gui.platform.base.requester - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.platform.base.requester.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.cancelCallback (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.isOpened (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.rollback (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.show (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.isResumeLocked (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.snapshort (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.close (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.hide (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.resume (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.isSuspended (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.isVisible (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.suspend (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.getWaiting (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting.getWaitingView (Runtime class dictionary)
- gui.platform.base.requester.Waiting - **DECLARES_METHOD** -> gui.platform.base.requester.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.platform.base.requester.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.platform.base.requester.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.platform.base.requester.SequenceIDGenerator - **DECLARES_METHOD** -> gui.platform.base.requester.SequenceIDGenerator.max (Runtime class dictionary)
- gui.platform.base.requester.SequenceIDGenerator - **DECLARES_METHOD** -> gui.platform.base.requester.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.platform.base.requester.SequenceIDGenerator - **DECLARES_METHOD** -> gui.platform.base.requester.SequenceIDGenerator.next (Runtime class dictionary)
- gui.platform.base.requester.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.platform.base.requester.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.platform.base.requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.base.requester - **IMPORTS** -> gui.platform.base.logger (Runtime module namespace reference)
- gui.platform.base.requester.Pending - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.requester.Pending - **DECLARES_PROPERTY** -> gui.platform.base.requester.Pending.requestId (Runtime property descriptor)
- gui.platform.base.requester.Pending - **DECLARES_METHOD** -> gui.platform.base.requester.Pending.release (Runtime class dictionary)
- gui.platform.base.requester.Pending - **DECLARES_METHOD** -> gui.platform.base.requester.Pending.wait (Runtime class dictionary)