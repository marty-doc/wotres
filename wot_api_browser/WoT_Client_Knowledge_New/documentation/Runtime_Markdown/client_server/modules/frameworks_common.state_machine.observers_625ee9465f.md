# frameworks_common.state_machine.observers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/frameworks_common.state_machine.observers
- **Objects:** 56
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.observers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/observers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseStateObserver", 
    "OneshotStateIdsObserver", 
    "State", 
    "StateError", 
    "StateIdsObserver", 
    "StateObserversContainer", 
    "_LifetimeWrapper", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.BaseStateObserver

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

### frameworks_common.state_machine.observers.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.OneshotStateIdsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_tryDisconnect", 
    "clear", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.OneshotStateIdsObserver._tryDisconnect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.OneshotStateIdsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.OneshotStateIdsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.OneshotStateIdsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.OneshotStateIdsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.OneshotStateIdsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.OneshotStateIdsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.OneshotStateIdsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### frameworks_common.state_machine.observers.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateError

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateIdsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateIdsObserver.getStateIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.StateIdsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateIdsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.StateIdsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateObserversContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_observers", 
    "addObserver", 
    "clear", 
    "isObservingState", 
    "onStateChanged", 
    "removeObserver"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateObserversContainer.addObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.StateObserversContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateObserversContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.StateObserversContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateObserversContainer.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.StateObserversContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateObserversContainer.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.StateObserversContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers.StateObserversContainer.removeObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers.StateObserversContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers._LifetimeWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "makeCallable", 
    "trackedObj"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frameworks_common.state_machine.observers._LifetimeWrapper.makeCallable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.observers._LifetimeWrapper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model

### frameworks_common.state_machine.observers._LifetimeWrapper.trackedObj

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.observers._LifetimeWrapper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

## Relationships

- frameworks_common.state_machine.observers.StateObserversContainer - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.observers.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.StateObserversContainer.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.observers.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.StateObserversContainer.removeObserver (Runtime class dictionary)
- frameworks_common.state_machine.observers.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.StateObserversContainer.clear (Runtime class dictionary)
- frameworks_common.state_machine.observers.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.StateObserversContainer.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.observers.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.StateObserversContainer.addObserver (Runtime class dictionary)
- frameworks_common.state_machine.observers.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- frameworks_common.state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.BaseStateObserver.clear (Runtime class dictionary)
- frameworks_common.state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- frameworks_common.state_machine.observers.OneshotStateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- frameworks_common.state_machine.observers.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.OneshotStateIdsObserver.onExitState (Runtime class dictionary)
- frameworks_common.state_machine.observers.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.OneshotStateIdsObserver._tryDisconnect (Runtime class dictionary)
- frameworks_common.state_machine.observers.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.OneshotStateIdsObserver.clear (Runtime class dictionary)
- frameworks_common.state_machine.observers.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.OneshotStateIdsObserver.onEnterState (Runtime class dictionary)
- frameworks_common.state_machine.observers - **IMPORTS** -> weakref (Runtime module namespace reference)
- frameworks_common.state_machine.observers.StateError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.observers.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getMachine (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.addChild (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getTransitions (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isSingular (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getEnteredChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State._onExited (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isInitial (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getRecursiveChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getHistoryStates (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isParallel (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.removeTransition (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isEntered (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isCompound (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.exit (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.addChildState (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isHistory (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isAtomic (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.configure (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getInitial (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.removeChildState (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.addTransition (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.clear (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.isFinal (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getStateID (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.enter (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State.getFlags (Runtime class dictionary)
- frameworks_common.state_machine.observers.State - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.State._onEntered (Runtime class dictionary)
- frameworks_common.state_machine.observers - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks_common.state_machine.observers.StateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.observers.StateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.StateIdsObserver.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.observers.StateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.observers.StateIdsObserver.getStateIDs (Runtime class dictionary)
- frameworks_common.state_machine.observers._LifetimeWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.observers._LifetimeWrapper - **DECLARES_METHOD** -> frameworks_common.state_machine.observers._LifetimeWrapper.makeCallable (Runtime class dictionary)
- frameworks_common.state_machine.observers._LifetimeWrapper - **DECLARES_PROPERTY** -> frameworks_common.state_machine.observers._LifetimeWrapper.trackedObj (Runtime property descriptor)