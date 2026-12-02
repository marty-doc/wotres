# gui.lobby_state_machine.transitions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lobby_state_machine.transitions
- **Objects:** 61
- **Updated:** 2026-12-02 11:14:27

## Objects

### gui.lobby_state_machine.transitions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/transitions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseTransition", 
    "ConditionalTransition", 
    "GuardTransition", 
    "HijackTransition", 
    "NavigationEvent", 
    "NavigationTransition", 
    "State", 
    "StateEvent", 
    "TransitionType", 
    "_StopEvent", 
    "_StopTransition", 
    "absolute_import", 
    "first", 
    "sys"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition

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

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition.getSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition.getTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.BaseTransition.setTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.ConditionalTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.ConditionalTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.ConditionalTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.GuardTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.ConditionalTransition"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.GuardTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.GuardTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.GuardTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.GuardTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.HijackTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.HijackTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.HijackTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.NavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.transitions.NavigationTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.NavigationTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.NavigationTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.NavigationTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.NavigationTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State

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

### gui.lobby_state_machine.transitions.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.transitions.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.StateEvent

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

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.transitions.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions.StateEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.transitions.TransitionType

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

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.TransitionType._member_type_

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
  "owner_class": "gui.lobby_state_machine.transitions.TransitionType"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_state_machine.transitions._StopEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.transitions._StopTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions._StopTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions._StopTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions._StopTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.transitions._StopTransition"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.transitions.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.lobby_state_machine.transitions.NavigationTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.NavigationTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.NavigationTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.NavigationTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.NavigationTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.transitions.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.transitions.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.lobby_state_machine.transitions.TransitionType - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.TransitionType._member_type_ (Runtime class dictionary)
- gui.lobby_state_machine.transitions.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.transitions.StateEvent - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.StateEvent.getArgument (Runtime class dictionary)
- gui.lobby_state_machine.transitions - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.lobby_state_machine.transitions._StopTransition - **INHERITS** -> gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions._StopTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions._StopTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions._StopTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions._StopTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.transitions.GuardTransition - **INHERITS** -> gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.GuardTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.GuardTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.GuardTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.GuardTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.ConditionalTransition - **INHERITS** -> gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.ConditionalTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.ConditionalTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.HijackTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.HijackTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.HijackTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.HijackTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions._StopEvent - **INHERITS** -> gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.transitions.BaseTransition - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.BaseTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.BaseTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.BaseTransition.setTarget (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.BaseTransition.getType (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.BaseTransition.getTargets (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.BaseTransition.getSource (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.transitions.BaseTransition.clear (Runtime class dictionary)