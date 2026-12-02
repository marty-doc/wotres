# one_time_gift.gui.state_machine.machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.state_machine.machine
- **Objects:** 66
- **Updated:** 2026-12-02 11:22:15

## Objects

### one_time_gift.gui.state_machine.machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/state_machine/machine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ConditionTransition", 
    "OTGEvent", 
    "OTGStateID", 
    "OneTimeGiftStateMachine", 
    "State", 
    "StateFlags", 
    "StateMachine", 
    "StringEventTransition", 
    "absolute_import", 
    "helpers", 
    "states"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.ConditionTransition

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

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.ConditionTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.ConditionTransition"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.ConditionTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.ConditionTransition"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.OTGEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.machine.OTGStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ENTERED", 
    "ENTERED_INITIAL", 
    "ERROR", 
    "FINAL", 
    "INFO", 
    "INTRO", 
    "REWARD_ADDITIONAL", 
    "REWARD_BRANCH_FULL", 
    "REWARD_BRANCH_NEWBIE", 
    "REWARD_COLLECTOR", 
    "ROOT", 
    "ROOT_START", 
    "ROOT_WAIT", 
    "SELECTION", 
    "SELECTION_EMPTY", 
    "SELECTION_FULL", 
    "SELECTION_HISTORY", 
    "SELECTION_INITIAL", 
    "SELECTION_NEWBIE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.machine.State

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

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.machine.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateFlags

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

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine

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

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface, Timers and Scheduling

### one_time_gift.gui.state_machine.machine.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.state_machine.machine.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.machine.StringEventTransition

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

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.machine.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.machine.StringEventTransition"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- one_time_gift.gui.state_machine.machine.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.StringEventTransition - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StringEventTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.ConditionTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.ConditionTransition - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.ConditionTransition.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.ConditionTransition - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.ConditionTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.post (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._process (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.start (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine - **IMPORTS** -> one_time_gift.gui.state_machine.states (Runtime module namespace reference)
- one_time_gift.gui.state_machine.machine.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.addChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getTransitions (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isSingular (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getEnteredChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State._onExited (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getRecursiveChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getHistoryStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isParallel (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.removeTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isCompound (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.exit (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.addChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isHistory (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isAtomic (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.removeChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.addTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.isFinal (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.removeChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getStateID (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.enter (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State.getFlags (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.machine.State._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine - **IMPORTS** -> one_time_gift.gui.state_machine.state_helpers (Runtime module namespace reference)
- one_time_gift.gui.state_machine.machine.OTGStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.OTGEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)