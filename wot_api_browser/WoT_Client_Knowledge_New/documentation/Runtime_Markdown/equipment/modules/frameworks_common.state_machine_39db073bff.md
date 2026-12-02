# frameworks_common.state_machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine
- **Objects:** 94
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BaseStateObserver", 
    "BaseTransition", 
    "ConditionTransition", 
    "OneshotStateIdsObserver", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "StateIdsObserver", 
    "StateMachine", 
    "StateObserversContainer", 
    "StringEvent", 
    "StringEventTransition", 
    "absolute_import", 
    "events", 
    "exceptions", 
    "machine", 
    "node", 
    "observers", 
    "states", 
    "transitions", 
    "validator", 
    "visitor"
  ]
}

### frameworks_common.state_machine.BaseStateObserver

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

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.BaseTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BaseTransition__priority", 
    "_BaseTransition__targets", 
    "_BaseTransition__type", 
    "clear", 
    "execute", 
    "getPriority", 
    "getSource", 
    "getTargets", 
    "getType", 
    "setTarget"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

### frameworks_common.state_machine.BaseTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseTransition"
}

### frameworks_common.state_machine.BaseTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseTransition"
}

### frameworks_common.state_machine.BaseTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseTransition"
}

### frameworks_common.state_machine.BaseTransition.getSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseTransition"
}

### frameworks_common.state_machine.BaseTransition.getTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseTransition"
}

### frameworks_common.state_machine.BaseTransition.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseTransition"
}

### frameworks_common.state_machine.BaseTransition.setTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.BaseTransition"
}

### frameworks_common.state_machine.ConditionTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ConditionTransition__condition", 
    "_ConditionTransition__invert", 
    "_Node__counter", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### frameworks_common.state_machine.ConditionTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.ConditionTransition"
}

### frameworks_common.state_machine.ConditionTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.ConditionTransition"
}

### frameworks_common.state_machine.OneshotStateIdsObserver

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

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.OneshotStateIdsObserver._tryDisconnect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.OneshotStateIdsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.OneshotStateIdsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.OneshotStateIdsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.State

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

### frameworks_common.state_machine.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

**Additional Topics:** Resources and Configuration

### frameworks_common.state_machine.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.State"
}

### frameworks_common.state_machine.StateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateEvent"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.StateIdsObserver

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

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateIdsObserver.getStateIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateIdsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### frameworks_common.state_machine.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

**Additional Topics:** Store and Purchases

### frameworks_common.state_machine.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

**Additional Topics:** Timers and Scheduling

### frameworks_common.state_machine.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

**Additional Topics:** Platform and System Integration

### frameworks_common.state_machine.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateMachine"
}

### frameworks_common.state_machine.StateObserversContainer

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

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateObserversContainer.addObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateObserversContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateObserversContainer.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateObserversContainer.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StateObserversContainer.removeObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.StringEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.StringEvent"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.StringEventTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.StringEventTransition"
}

**Additional Topics:** Events and Handlers

## Relationships

- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.node (Runtime module namespace reference)
- frameworks_common.state_machine.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.StringEventTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.StringEventTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.ConditionTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.ConditionTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.ConditionTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.ConditionTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.ConditionTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.StateObserversContainer.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.StateObserversContainer.removeObserver (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.StateObserversContainer.clear (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.StateObserversContainer.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.StateObserversContainer.addObserver (Runtime class dictionary)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- frameworks_common.state_machine.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.StateEvent - **DECLARES_METHOD** -> frameworks_common.state_machine.StateEvent.getArgument (Runtime class dictionary)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.states (Runtime module namespace reference)
- frameworks_common.state_machine.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getMachine (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.addChild (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getTransitions (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isSingular (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getEnteredChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State._onExited (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isInitial (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getRecursiveChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getHistoryStates (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isParallel (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.removeTransition (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isEntered (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isCompound (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.exit (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.addChildState (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isHistory (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isAtomic (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.configure (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getInitial (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.removeChildState (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.addTransition (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.clear (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.isFinal (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getStateID (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.enter (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State.getFlags (Runtime class dictionary)
- frameworks_common.state_machine.State - **DECLARES_METHOD** -> frameworks_common.state_machine.State._onEntered (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.StateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.StateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.StateIdsObserver.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.StateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.StateIdsObserver.getStateIDs (Runtime class dictionary)
- frameworks_common.state_machine.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- frameworks_common.state_machine.StringEvent - **DECLARES_PROPERTY** -> frameworks_common.state_machine.StringEvent.token (Runtime property descriptor)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.transitions (Runtime module namespace reference)
- frameworks_common.state_machine.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.observers (Runtime module namespace reference)
- frameworks_common.state_machine.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.removeState (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.stop (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.connect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.disconnect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.post (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__select (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.getStateByID (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.addState (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._process (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.start (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.isStateEntered (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine.isRunning (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- frameworks_common.state_machine.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.OneshotStateIdsObserver.onExitState (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.OneshotStateIdsObserver._tryDisconnect (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.OneshotStateIdsObserver.clear (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.OneshotStateIdsObserver.onEnterState (Runtime class dictionary)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.machine (Runtime module namespace reference)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.validator (Runtime module namespace reference)
- frameworks_common.state_machine.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseStateObserver.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseStateObserver.onExitState (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseStateObserver.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseStateObserver.clear (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver - **DECLARES_METHOD** -> frameworks_common.state_machine.BaseStateObserver.onEnterState (Runtime class dictionary)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.exceptions (Runtime module namespace reference)
- frameworks_common.state_machine - **IMPORTS** -> frameworks_common.state_machine.events (Runtime module namespace reference)