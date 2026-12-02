# AvatarInputHandler.StrategicCamerasInterpolator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/AvatarInputHandler.StrategicCamerasInterpolator
- **Objects:** 22
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.StrategicCamerasInterpolator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/StrategicCamerasInterpolator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "Event", 
    "EventManager", 
    "Math", 
    "StrategicCamerasInterpolator", 
    "_EASING_METHOD", 
    "_INTERPOLATION_TIME", 
    "absolute_import", 
    "math_utils"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer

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

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.StrategicCamerasInterpolator.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.Event"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.EventManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.EventManager"
}

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.EventManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrategicCamerasInterpolator__cameraUpdate", 
    "_StrategicCamerasInterpolator__setupCamera", 
    "destroy", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__setupCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialState, finalState, initialFov, finalFov)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator._EASING_METHOD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.StrategicCamerasInterpolator._INTERPOLATION_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Controls and Input

## Relationships

- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager - **DECLARES_PROPERTY** -> AvatarInputHandler.StrategicCamerasInterpolator.EventManager.hasAnyListener (Runtime property descriptor)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.EventManager.clear (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.EventManager.register (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__setupCamera (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.enable (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.disable (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.destroy (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.StrategicCamerasInterpolator.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator.Event - **DECLARES_METHOD** -> AvatarInputHandler.StrategicCamerasInterpolator.Event.clear (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator - **IMPORTS** -> Math (Runtime module namespace reference)