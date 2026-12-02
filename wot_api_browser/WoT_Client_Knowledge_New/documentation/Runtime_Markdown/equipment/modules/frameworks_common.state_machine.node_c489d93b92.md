# frameworks_common.state_machine.node

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine.node
- **Objects:** 15
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.node

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/node.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Node", 
    "NodeError", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "weakref"
  ]
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node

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

### frameworks_common.state_machine.node.Node._Node__genID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.getChildByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.getChildren

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.getNodeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.Node.visitInOrder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.node.Node"
}

**Additional Topics:** XML and Game Configuration

### frameworks_common.state_machine.node.NodeError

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

### frameworks_common.state_machine.node.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** XML and Game Configuration

## Relationships

- frameworks_common.state_machine.node - **IMPORTS** -> weakref (Runtime module namespace reference)
- frameworks_common.state_machine.node.Node - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.addChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.getChildren (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.visitInOrder (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node._removeChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.getParent (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node._addChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.clear (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.getChildByIndex (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.getNodeID (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node - **DECLARES_METHOD** -> frameworks_common.state_machine.node.Node._Node__genID (Runtime class dictionary)
- frameworks_common.state_machine.node.NodeError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)