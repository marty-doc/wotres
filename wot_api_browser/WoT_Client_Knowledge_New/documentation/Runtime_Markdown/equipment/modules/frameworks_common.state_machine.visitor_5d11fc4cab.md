# frameworks_common.state_machine.visitor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine.visitor
- **Objects:** 28
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.visitor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/visitor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseTransition", 
    "Node", 
    "NodeError", 
    "absolute_import", 
    "getAncestors", 
    "getDescendantIndex", 
    "getEffectiveTargetStates", 
    "getLCA", 
    "getTransitionDomain", 
    "isDescendantOf", 
    "typing"
  ]
}

### frameworks_common.state_machine.visitor.BaseTransition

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

### frameworks_common.state_machine.visitor.BaseTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition"
}

### frameworks_common.state_machine.visitor.BaseTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition"
}

### frameworks_common.state_machine.visitor.BaseTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition"
}

### frameworks_common.state_machine.visitor.BaseTransition.getSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition"
}

### frameworks_common.state_machine.visitor.BaseTransition.getTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition"
}

### frameworks_common.state_machine.visitor.BaseTransition.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition"
}

### frameworks_common.state_machine.visitor.BaseTransition.setTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition"
}

### frameworks_common.state_machine.visitor.Node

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

### frameworks_common.state_machine.visitor.Node._Node__genID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.getChildByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.getChildren

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.getNodeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.Node.visitInOrder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.visitor.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.NodeError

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

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.visitor.getAncestors

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks_common.state_machine.visitor.getDescendantIndex

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks_common.state_machine.visitor.getEffectiveTargetStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (transition, history)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### frameworks_common.state_machine.visitor.getLCA

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks_common.state_machine.visitor.getTransitionDomain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks_common.state_machine.visitor.isDescendantOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node, ancestor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frameworks_common.state_machine.visitor.Node - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.addChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.getChildren (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.visitInOrder (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node._removeChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.getParent (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node._addChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.clear (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.getChildByIndex (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.getNodeID (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.Node._Node__genID (Runtime class dictionary)
- frameworks_common.state_machine.visitor.NodeError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.visitor - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks_common.state_machine.visitor.BaseTransition - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.visitor.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition - **DECLARES_METHOD** -> frameworks_common.state_machine.visitor.BaseTransition.clear (Runtime class dictionary)