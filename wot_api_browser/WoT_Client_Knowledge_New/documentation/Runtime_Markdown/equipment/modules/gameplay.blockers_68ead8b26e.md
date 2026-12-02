# gameplay.blockers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gameplay.blockers
- **Objects:** 64
- **Updated:** 2026-12-02 11:00:04

## Objects

### gameplay.blockers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gameplay/blockers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncEvent", 
    "BlockableTransition", 
    "BlockingState", 
    "BlockingStateMixin", 
    "State", 
    "StateFlags", 
    "StringEventTransition", 
    "_logger", 
    "absolute_import", 
    "chain", 
    "logging", 
    "typing", 
    "weakref", 
    "wg_async"
  ]
}

### gameplay.blockers.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.blockers.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.blockers.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.blockers.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers

### gameplay.blockers.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.blockers.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.blockers.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.blockers.BlockableTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Node__counter", 
    "_repostWhenUnblocked", 
    "_sourceAndTargetSatisfied", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

### gameplay.blockers.BlockableTransition._repostWhenUnblocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockableTransition"
}

### gameplay.blockers.BlockableTransition._sourceAndTargetSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockableTransition"
}

### gameplay.blockers.BlockableTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockableTransition"
}

### gameplay.blockers.BlockableTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockableTransition"
}

### gameplay.blockers.BlockingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "clear"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State", 
    "gameplay.blockers.BlockingStateMixin"
  ]
}

### gameplay.blockers.BlockingState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingState"
}

### gameplay.blockers.BlockingStateMixin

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

### gameplay.blockers.BlockingStateMixin._Blocker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.addEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.addExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.blockerClearLifetimeStateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.clearBlockers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.enterBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.exitBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.waitEnterBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.BlockingStateMixin.waitExitBlockersSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.BlockingStateMixin"
}

### gameplay.blockers.State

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

### gameplay.blockers.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

**Additional Topics:** Resources and Configuration

### gameplay.blockers.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.State"
}

### gameplay.blockers.StateFlags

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

### gameplay.blockers.StringEventTransition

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

### gameplay.blockers.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.StringEventTransition"
}

**Additional Topics:** Events and Handlers

### gameplay.blockers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### gameplay.blockers.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.blockers.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.chain"
}

### gameplay.blockers.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.blockers.chain"
}

### gameplay.blockers.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

## Relationships

- gameplay.blockers.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gameplay.blockers.StringEventTransition - **DECLARES_METHOD** -> gameplay.blockers.StringEventTransition.execute (Runtime class dictionary)
- gameplay.blockers - **IMPORTS** -> logging (Runtime module namespace reference)
- gameplay.blockers.BlockingState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.blockers.BlockingState - **INHERITS** -> gameplay.blockers.BlockingStateMixin (Runtime class __bases__)
- gameplay.blockers.BlockingState - **DECLARES_METHOD** -> gameplay.blockers.BlockingState.clear (Runtime class dictionary)
- gameplay.blockers.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.blockers.chain - **DECLARES_METHOD** -> gameplay.blockers.chain.from_iterable (Runtime class dictionary)
- gameplay.blockers.chain - **DECLARES_METHOD** -> gameplay.blockers.chain.next (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin.exitBlockersSatisfied (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin.addExitBlocker (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin.waitEnterBlockersSatisfied (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin.waitExitBlockersSatisfied (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **DECLARES_PROPERTY** -> gameplay.blockers.BlockingStateMixin.blockerClearLifetimeStateID (Runtime property descriptor)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin._Blocker (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin.addEnterBlocker (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin.enterBlockersSatisfied (Runtime class dictionary)
- gameplay.blockers.BlockingStateMixin - **DECLARES_METHOD** -> gameplay.blockers.BlockingStateMixin.clearBlockers (Runtime class dictionary)
- gameplay.blockers.BlockableTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gameplay.blockers.BlockableTransition - **DECLARES_METHOD** -> gameplay.blockers.BlockableTransition._repostWhenUnblocked (Runtime class dictionary)
- gameplay.blockers.BlockableTransition - **DECLARES_METHOD** -> gameplay.blockers.BlockableTransition.execute (Runtime class dictionary)
- gameplay.blockers.BlockableTransition - **DECLARES_METHOD** -> gameplay.blockers.BlockableTransition._sourceAndTargetSatisfied (Runtime class dictionary)
- gameplay.blockers.BlockableTransition - **DECLARES_METHOD** -> gameplay.blockers.BlockableTransition.clear (Runtime class dictionary)
- gameplay.blockers.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- gameplay.blockers.AsyncEvent - **DECLARES_METHOD** -> gameplay.blockers.AsyncEvent.set (Runtime class dictionary)
- gameplay.blockers.AsyncEvent - **DECLARES_METHOD** -> gameplay.blockers.AsyncEvent.clear (Runtime class dictionary)
- gameplay.blockers.AsyncEvent - **DECLARES_METHOD** -> gameplay.blockers.AsyncEvent._cancel (Runtime class dictionary)
- gameplay.blockers.AsyncEvent - **DECLARES_METHOD** -> gameplay.blockers.AsyncEvent.is_set (Runtime class dictionary)
- gameplay.blockers.AsyncEvent - **DECLARES_METHOD** -> gameplay.blockers.AsyncEvent.destroy (Runtime class dictionary)
- gameplay.blockers.AsyncEvent - **DECLARES_METHOD** -> gameplay.blockers.AsyncEvent.wait (Runtime class dictionary)
- gameplay.blockers - **IMPORTS** -> weakref (Runtime module namespace reference)
- gameplay.blockers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gameplay.blockers.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getMachine (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isMachine (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.addChild (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getTransitions (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isSingular (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getEnteredChildrenStates (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State._onExited (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isInitial (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getRecursiveChildrenStates (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getHistoryStates (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isParallel (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.removeTransition (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isEntered (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isCompound (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.exit (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.addChildState (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isHistory (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isAtomic (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.configure (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getInitial (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.removeChildState (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.addTransition (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.clear (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.isFinal (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getChildrenStates (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.removeChild (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getStateID (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.enter (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State.getFlags (Runtime class dictionary)
- gameplay.blockers.State - **DECLARES_METHOD** -> gameplay.blockers.State._onEntered (Runtime class dictionary)
- gameplay.blockers - **IMPORTS** -> typing (Runtime module namespace reference)
- gameplay.blockers.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)