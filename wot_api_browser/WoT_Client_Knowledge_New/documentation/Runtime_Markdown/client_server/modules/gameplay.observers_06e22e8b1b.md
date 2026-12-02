# gameplay.observers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gameplay.observers
- **Objects:** 24
- **Updated:** 2026-12-02 11:00:04

## Objects

### gameplay.observers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gameplay/observers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseStateObserver", 
    "BlockingStateClearObserver", 
    "BlockingStateMixin", 
    "absolute_import", 
    "defaultdict"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateClearObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateClearObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateClearObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateClearObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateClearObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_Blocker", 
    "addEnterBlocker", 
    "addExitBlocker", 
    "blockerClearLifetimeStateID", 
    "clearBlockers", 
    "enterBlockersSatisfied", 
    "exitBlockersSatisfied", 
    "waitEnterBlockersSatisfied", 
    "waitExitBlockersSatisfied"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin._Blocker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.addEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.addExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.blockerClearLifetimeStateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.clearBlockers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.enterBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.exitBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.waitEnterBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.BlockingStateMixin.waitExitBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gameplay.observers.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.observers.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- gameplay.observers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gameplay.observers.defaultdict - **DECLARES_METHOD** -> gameplay.observers.defaultdict.copy (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin.exitBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin.addExitBlocker (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin.waitEnterBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin.waitExitBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **DECLARES_PROPERTY** -> gameplay.observers.BlockingStateMixin.blockerClearLifetimeStateID (Runtime property descriptor)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin._Blocker (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin.addEnterBlocker (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin.enterBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.observers.BlockingStateMixin.clearBlockers (Runtime class dictionary)
- gameplay.observers.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.observers.BaseStateObserver - **DECLARES_METHOD** -> gameplay.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gameplay.observers.BaseStateObserver - **DECLARES_METHOD** -> gameplay.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- gameplay.observers.BaseStateObserver - **DECLARES_METHOD** -> gameplay.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- gameplay.observers.BaseStateObserver - **DECLARES_METHOD** -> gameplay.observers.BaseStateObserver.clear (Runtime class dictionary)
- gameplay.observers.BaseStateObserver - **DECLARES_METHOD** -> gameplay.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gameplay.observers.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.observers.BlockingStateClearObserver.onExitState (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.observers.BlockingStateClearObserver.isObservingState (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.observers.BlockingStateClearObserver.clear (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver - **DECLARES_METHOD** -> gameplay.observers.BlockingStateClearObserver.onEnterState (Runtime class dictionary)