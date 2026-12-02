# FlockExotic

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/FlockExotic
- **Objects:** 30
- **Updated:** 2026-12-02 10:56:51

## Objects

### FlockExotic

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/FlockExotic.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "CallbackDelayer", 
    "FlockExotic", 
    "FlockLike", 
    "FlockManager", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Math", 
    "_MATH_2PI", 
    "absolute_import", 
    "division", 
    "math", 
    "partial", 
    "random"
  ]
}

### FlockExotic.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### FlockExotic.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### FlockExotic.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### FlockExotic.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### FlockExotic.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Timers and Scheduling

### FlockExotic.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### FlockExotic.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### FlockExotic.FlockExotic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FlockExotic__createMotor", 
    "_FlockExotic__getRandomSpawnPos", 
    "_FlockExotic__getRandomTargetPos", 
    "_FlockExotic__loadModels", 
    "_FlockExotic__removeModel", 
    "_FlockExotic__removeModels", 
    "name", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onTrigger", 
    "prerequisites"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "Flock.FlockLike", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### FlockExotic.FlockExotic._FlockExotic__createMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positionStart, positionEnd, speed, flightTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__getRandomSpawnPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__getRandomTargetPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__loadModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

**Additional Topics:** Battle Modes and Scenarios

### FlockExotic.FlockExotic._FlockExotic__removeModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

**Additional Topics:** Battle Modes and Scenarios

### FlockExotic.FlockExotic._FlockExotic__removeModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

**Additional Topics:** Battle Modes and Scenarios

### FlockExotic.FlockExotic.name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.onTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockLike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_DIST_SQ", 
    "_FlockLike__SoundNames", 
    "_addSound", 
    "_delSound", 
    "_getModelsToLoad", 
    "_loadModels", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FlockExotic.FlockLike._addSound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockLike"
}

**Additional Topics:** Sound and Audio

### FlockExotic.FlockLike._delSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockLike"
}

**Additional Topics:** Sound and Audio

### FlockExotic.FlockLike._getModelsToLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockLike"
}

**Additional Topics:** Battle Modes and Scenarios

### FlockExotic.FlockLike._loadModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockLike"
}

**Additional Topics:** Battle Modes and Scenarios

### FlockExotic.FlockLike.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockExotic.FlockLike"
}

**Additional Topics:** Damage and Destruction

### FlockExotic.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### FlockExotic.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### FlockExotic._MATH_2PI

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.28318530718

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### FlockExotic.partial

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

## Relationships

- FlockExotic - **IMPORTS** -> FlockManager (Runtime module namespace reference)
- FlockExotic.FlockLike - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- FlockExotic.FlockLike - **DECLARES_METHOD** -> FlockExotic.FlockLike._addSound (Runtime class dictionary)
- FlockExotic.FlockLike - **DECLARES_METHOD** -> FlockExotic.FlockLike._getModelsToLoad (Runtime class dictionary)
- FlockExotic.FlockLike - **DECLARES_METHOD** -> FlockExotic.FlockLike._loadModels (Runtime class dictionary)
- FlockExotic.FlockLike - **DECLARES_METHOD** -> FlockExotic.FlockLike.destroy (Runtime class dictionary)
- FlockExotic.FlockLike - **DECLARES_METHOD** -> FlockExotic.FlockLike._delSound (Runtime class dictionary)
- FlockExotic.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- FlockExotic - **IMPORTS** -> random (Runtime module namespace reference)
- FlockExotic.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- FlockExotic.CallbackDelayer - **DECLARES_METHOD** -> FlockExotic.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- FlockExotic.CallbackDelayer - **DECLARES_METHOD** -> FlockExotic.CallbackDelayer.delayCallback (Runtime class dictionary)
- FlockExotic.CallbackDelayer - **DECLARES_METHOD** -> FlockExotic.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- FlockExotic.CallbackDelayer - **DECLARES_METHOD** -> FlockExotic.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- FlockExotic.CallbackDelayer - **DECLARES_METHOD** -> FlockExotic.CallbackDelayer.destroy (Runtime class dictionary)
- FlockExotic.CallbackDelayer - **DECLARES_METHOD** -> FlockExotic.CallbackDelayer.stopCallback (Runtime class dictionary)
- FlockExotic - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- FlockExotic - **IMPORTS** -> math (Runtime module namespace reference)
- FlockExotic - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- FlockExotic.FlockExotic - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- FlockExotic.FlockExotic - **INHERITS** -> Flock.FlockLike (Runtime class __bases__)
- FlockExotic.FlockExotic - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic._FlockExotic__getRandomSpawnPos (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic.name (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic._FlockExotic__removeModels (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic._FlockExotic__loadModels (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic.onEnterWorld (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic._FlockExotic__createMotor (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic.prerequisites (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic.onLeaveWorld (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic.onTrigger (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic._FlockExotic__removeModel (Runtime class dictionary)
- FlockExotic.FlockExotic - **DECLARES_METHOD** -> FlockExotic.FlockExotic._FlockExotic__getRandomTargetPos (Runtime class dictionary)
- FlockExotic - **IMPORTS** -> Math (Runtime module namespace reference)