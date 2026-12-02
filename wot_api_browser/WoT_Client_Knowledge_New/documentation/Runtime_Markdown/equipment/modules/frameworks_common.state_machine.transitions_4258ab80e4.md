# frameworks_common.state_machine.transitions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine.transitions
- **Objects:** 32
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.transitions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/transitions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseTransition", 
    "ConditionTransition", 
    "IntEnum", 
    "Node", 
    "StringEvent", 
    "StringEventTransition", 
    "TransitionType", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

### frameworks_common.state_machine.transitions.BaseTransition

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

### frameworks_common.state_machine.transitions.BaseTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.BaseTransition"
}

### frameworks_common.state_machine.transitions.BaseTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.BaseTransition"
}

### frameworks_common.state_machine.transitions.BaseTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.BaseTransition"
}

### frameworks_common.state_machine.transitions.BaseTransition.getSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.BaseTransition"
}

### frameworks_common.state_machine.transitions.BaseTransition.getTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.BaseTransition"
}

### frameworks_common.state_machine.transitions.BaseTransition.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.BaseTransition"
}

### frameworks_common.state_machine.transitions.BaseTransition.setTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.BaseTransition"
}

### frameworks_common.state_machine.transitions.ConditionTransition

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

### frameworks_common.state_machine.transitions.ConditionTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.ConditionTransition"
}

### frameworks_common.state_machine.transitions.ConditionTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.ConditionTransition"
}

### frameworks_common.state_machine.transitions.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### frameworks_common.state_machine.transitions.IntEnum._member_type_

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
  "owner_class": "frameworks_common.state_machine.transitions.IntEnum"
}

**Additional Topics:** Localization and Text

### frameworks_common.state_machine.transitions.Node

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Node__children", 
    "_Node__counter", 
    "_Node__genID", 
    "_Node__id", 
    "_Node__parent", 
    "_addChild", 
    "_removeChild", 
    "addChild", 
    "clear", 
    "getChildByIndex", 
    "getChildren", 
    "getNodeID", 
    "getParent", 
    "removeChild", 
    "visitInOrder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node._Node__genID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.getChildByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.getChildren

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.getNodeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.Node.visitInOrder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.transitions.StringEvent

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

### frameworks_common.state_machine.transitions.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.transitions.StringEvent"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.transitions.StringEventTransition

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

### frameworks_common.state_machine.transitions.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.transitions.StringEventTransition"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.transitions.TransitionType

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

### frameworks_common.state_machine.transitions.TransitionType._member_type_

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
  "owner_class": "frameworks_common.state_machine.transitions.TransitionType"
}

**Additional Topics:** Localization and Text

## Relationships

- frameworks_common.state_machine.transitions.Node - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.addChild (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.getChildren (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.visitInOrder (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node._removeChild (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.getParent (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node._addChild (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.clear (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.getChildByIndex (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.getNodeID (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.transitions.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.Node._Node__genID (Runtime class dictionary)
- frameworks_common.state_machine.transitions.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.transitions.StringEventTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.StringEventTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.transitions.ConditionTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.transitions.ConditionTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.ConditionTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.transitions.ConditionTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.ConditionTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.transitions.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- frameworks_common.state_machine.transitions.TransitionType - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.TransitionType._member_type_ (Runtime class dictionary)
- frameworks_common.state_machine.transitions - **IMPORTS** -> weakref (Runtime module namespace reference)
- frameworks_common.state_machine.transitions.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- frameworks_common.state_machine.transitions.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frameworks_common.state_machine.transitions.IntEnum - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.IntEnum._member_type_ (Runtime class dictionary)
- frameworks_common.state_machine.transitions - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks_common.state_machine.transitions.BaseTransition - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.transitions.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.transitions.BaseTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.transitions.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- frameworks_common.state_machine.transitions.StringEvent - **DECLARES_PROPERTY** -> frameworks_common.state_machine.transitions.StringEvent.token (Runtime property descriptor)