# helpers.CallbackDelayer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/helpers.CallbackDelayer
- **Objects:** 47
- **Updated:** 2026-12-02 11:18:09

## Objects

### helpers.CallbackDelayer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/CallbackDelayer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "Callable", 
    "CallbackDelayer", 
    "CallbackPauseManager", 
    "CallbacksSetByID", 
    "DelayedRequest", 
    "Dict", 
    "ICallbackDelayer", 
    "TimeDeltaMeter", 
    "absolute_import", 
    "functools", 
    "namedtuple", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model, Timers and Scheduling

### helpers.CallbackDelayer.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.Callable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model, Timers and Scheduling

### helpers.CallbackDelayer.CallbackDelayer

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager.pauseCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager.resumeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbackPauseManager.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbacksSetByID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CallbacksSetByID__callbackIDs", 
    "_CallbacksSetByID__funcWrapper", 
    "clear", 
    "delayCallback", 
    "hasDelayedCallbackID", 
    "stopCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbacksSetByID._CallbacksSetByID__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbacksSetByID.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbacksSetByID.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, seconds, function, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbacksSetByID.hasDelayedCallbackID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.CallbacksSetByID.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DelayedRequest(ID, queuedTime, delay, func, args, kwargs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "delay", 
    "func", 
    "kwargs", 
    "queuedTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking, Missions and Objectives

### helpers.CallbackDelayer.DelayedRequest.ID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DelayedRequest object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DelayedRequest object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest.delay

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest.func

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest.kwargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### helpers.CallbackDelayer.DelayedRequest.queuedTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking, Missions and Objectives

### helpers.CallbackDelayer.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.Dict"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.ICallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clearCallbacks", 
    "delayCallback", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.ICallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.ICallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.ICallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.ICallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.TimeDeltaMeter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.CallbackDelayer.TimeDeltaMeter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### helpers.CallbackDelayer.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

## Relationships

- helpers.CallbackDelayer.ICallbackDelayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer.ICallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.ICallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.ICallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.ICallbackDelayer.clearCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.ICallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.ICallbackDelayer.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.ICallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.ICallbackDelayer.stopCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer.CallbacksSetByID - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbacksSetByID.hasDelayedCallbackID (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbacksSetByID.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbacksSetByID.clear (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbacksSetByID._CallbacksSetByID__funcWrapper (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbacksSetByID.stopCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager.destroy (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackPauseManager.stopCallback (Runtime class dictionary)
- helpers.CallbackDelayer.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- helpers.CallbackDelayer.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer.Callable - **DECLARES_METHOD** -> helpers.CallbackDelayer.Callable._gorg (Runtime class dictionary)
- helpers.CallbackDelayer.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer.TimeDeltaMeter - **DECLARES_METHOD** -> helpers.CallbackDelayer.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- helpers.CallbackDelayer.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- helpers.CallbackDelayer.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- helpers.CallbackDelayer.Dict - **DECLARES_METHOD** -> helpers.CallbackDelayer.Dict._gorg (Runtime class dictionary)
- helpers.CallbackDelayer.DelayedRequest - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_METHOD** -> helpers.CallbackDelayer.DelayedRequest._make (Runtime class dictionary)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_PROPERTY** -> helpers.CallbackDelayer.DelayedRequest.args (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_METHOD** -> helpers.CallbackDelayer.DelayedRequest._replace (Runtime class dictionary)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_PROPERTY** -> helpers.CallbackDelayer.DelayedRequest.queuedTime (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_METHOD** -> helpers.CallbackDelayer.DelayedRequest._asdict (Runtime class dictionary)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_PROPERTY** -> helpers.CallbackDelayer.DelayedRequest.func (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_PROPERTY** -> helpers.CallbackDelayer.DelayedRequest.ID (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_PROPERTY** -> helpers.CallbackDelayer.DelayedRequest.delay (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest - **DECLARES_PROPERTY** -> helpers.CallbackDelayer.DelayedRequest.kwargs (Runtime property descriptor)
- helpers.CallbackDelayer - **IMPORTS** -> functools (Runtime module namespace reference)
- helpers.CallbackDelayer - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.CallbackDelayer.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- helpers.CallbackDelayer.CallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackDelayer.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackDelayer.destroy (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer - **DECLARES_METHOD** -> helpers.CallbackDelayer.CallbackDelayer.stopCallback (Runtime class dictionary)