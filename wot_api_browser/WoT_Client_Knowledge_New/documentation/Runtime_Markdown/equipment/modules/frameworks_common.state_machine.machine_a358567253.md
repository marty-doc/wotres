# frameworks_common.state_machine.machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine.machine
- **Objects:** 63
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/machine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseTransition", 
    "StateEvent", 
    "StateMachine", 
    "StateMachineError", 
    "StateObserversContainer", 
    "TransitionType", 
    "_InitialTransition", 
    "_logger", 
    "_states", 
    "absolute_import", 
    "chain", 
    "deque", 
    "logging", 
    "operator", 
    "typing", 
    "validator", 
    "visitor"
  ]
}

### frameworks_common.state_machine.machine.BaseTransition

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

### frameworks_common.state_machine.machine.BaseTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.setTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.StateEvent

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

### frameworks_common.state_machine.machine.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateEvent"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.machine.StateMachine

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

### frameworks_common.state_machine.machine.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.machine.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

**Additional Topics:** Store and Purchases

### frameworks_common.state_machine.machine.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

**Additional Topics:** Timers and Scheduling

### frameworks_common.state_machine.machine.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

**Additional Topics:** Platform and System Integration

### frameworks_common.state_machine.machine.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachineError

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

### frameworks_common.state_machine.machine.StateObserversContainer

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

### frameworks_common.state_machine.machine.StateObserversContainer.addObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.machine.StateObserversContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.machine.StateObserversContainer.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.machine.StateObserversContainer.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.machine.StateObserversContainer.removeObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks_common.state_machine.machine.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### frameworks_common.state_machine.machine.TransitionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.TransitionType"
}

**Additional Topics:** Localization and Text

### frameworks_common.state_machine.machine._InitialTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getSource"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### frameworks_common.state_machine.machine._InitialTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine._InitialTransition"
}

### frameworks_common.state_machine.machine._InitialTransition.getSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine._InitialTransition"
}

### frameworks_common.state_machine.machine._logger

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

### frameworks_common.state_machine.machine.chain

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

### frameworks_common.state_machine.machine.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.chain"
}

### frameworks_common.state_machine.machine.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.chain"
}

### frameworks_common.state_machine.machine.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.machine.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

### frameworks_common.state_machine.machine.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.machine.deque"
}

## Relationships

- frameworks_common.state_machine.machine.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.extend (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.appendleft (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.popleft (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.pop (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.remove (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.append (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.reverse (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.count (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.rotate (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.clear (Runtime class dictionary)
- frameworks_common.state_machine.machine.deque - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.deque.extendleft (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.post (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._process (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.start (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- frameworks_common.state_machine.machine - **IMPORTS** -> logging (Runtime module namespace reference)
- frameworks_common.state_machine.machine.StateObserversContainer - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateObserversContainer.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateObserversContainer.removeObserver (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateObserversContainer.clear (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateObserversContainer.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateObserversContainer.addObserver (Runtime class dictionary)
- frameworks_common.state_machine.machine.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.machine.chain - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.chain.from_iterable (Runtime class dictionary)
- frameworks_common.state_machine.machine.chain - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.chain.next (Runtime class dictionary)
- frameworks_common.state_machine.machine.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- frameworks_common.state_machine.machine.TransitionType - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.TransitionType._member_type_ (Runtime class dictionary)
- frameworks_common.state_machine.machine - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- frameworks_common.state_machine.machine.StateMachineError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.machine - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- frameworks_common.state_machine.machine.BaseTransition - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.BaseTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.machine - **IMPORTS** -> frameworks_common.state_machine.validator (Runtime module namespace reference)
- frameworks_common.state_machine.machine.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.machine.StateEvent - **DECLARES_METHOD** -> frameworks_common.state_machine.machine.StateEvent.getArgument (Runtime class dictionary)
- frameworks_common.state_machine.machine._InitialTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.machine._InitialTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine._InitialTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.machine._InitialTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.machine._InitialTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.machine - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks_common.state_machine.machine - **IMPORTS** -> operator (Runtime module namespace reference)
- frameworks_common.state_machine.machine - **IMPORTS** -> frameworks_common.state_machine.states (Runtime module namespace reference)