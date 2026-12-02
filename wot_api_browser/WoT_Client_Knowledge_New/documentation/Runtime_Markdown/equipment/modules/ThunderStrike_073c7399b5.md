# ThunderStrike

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ThunderStrike
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:07

## Objects

### ThunderStrike

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/ThunderStrike.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "Event", 
    "LOG_DEBUG_DEV", 
    "ThunderStrike", 
    "absolute_import"
  ]
}

### ThunderStrike.CallbackDelayer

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

### ThunderStrike.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ThunderStrike.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ThunderStrike.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ThunderStrike.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Timers and Scheduling

### ThunderStrike.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ThunderStrike.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ThunderStrike.Event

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

**Additional Topics:** Events and Handlers

### ThunderStrike.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.Event"
}

**Additional Topics:** Events and Handlers

### ThunderStrike.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### ThunderStrike.ThunderStrike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "hitThunderStrike"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ThunderStrike.ThunderStrike.hitThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ThunderStrike.ThunderStrike"
}

## Relationships

- ThunderStrike.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ThunderStrike.CallbackDelayer - **DECLARES_METHOD** -> ThunderStrike.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer - **DECLARES_METHOD** -> ThunderStrike.CallbackDelayer.delayCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer - **DECLARES_METHOD** -> ThunderStrike.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ThunderStrike.CallbackDelayer - **DECLARES_METHOD** -> ThunderStrike.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ThunderStrike.CallbackDelayer - **DECLARES_METHOD** -> ThunderStrike.CallbackDelayer.destroy (Runtime class dictionary)
- ThunderStrike.CallbackDelayer - **DECLARES_METHOD** -> ThunderStrike.CallbackDelayer.stopCallback (Runtime class dictionary)
- ThunderStrike.ThunderStrike - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ThunderStrike.ThunderStrike - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ThunderStrike.ThunderStrike - **DECLARES_METHOD** -> ThunderStrike.ThunderStrike.hitThunderStrike (Runtime class dictionary)
- ThunderStrike.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- ThunderStrike.Event - **DECLARES_METHOD** -> ThunderStrike.Event.clear (Runtime class dictionary)
- ThunderStrike - **IMPORTS** -> BigWorld (Runtime module namespace reference)