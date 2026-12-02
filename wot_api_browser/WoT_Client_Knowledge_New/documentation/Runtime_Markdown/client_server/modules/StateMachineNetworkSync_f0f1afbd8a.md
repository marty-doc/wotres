# StateMachineNetworkSync

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/StateMachineNetworkSync
- **Objects:** 9
- **Updated:** 2026-12-02 10:57:06

## Objects

### StateMachineNetworkSync

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/StateMachineNetworkSync.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ReplicableDynamicScriptComponent", 
    "StateMachineComponent", 
    "StateMachineNetworkSync", 
    "StateMachineNetworkSyncSystem", 
    "absolute_import", 
    "registerReplicableComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### StateMachineNetworkSync.ReplicableDynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### StateMachineNetworkSync.StateMachineComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "activeStateIndex", 
    "replicatedActiveStateIndex"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### StateMachineNetworkSync.StateMachineComponent.activeStateIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StateMachineNetworkSync.StateMachineComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### StateMachineNetworkSync.StateMachineComponent.replicatedActiveStateIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StateMachineNetworkSync.StateMachineComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### StateMachineNetworkSync.StateMachineNetworkSync

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "editorTitle"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### StateMachineNetworkSync.StateMachineNetworkSyncSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "StateMachineIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Platform and System Integration

### StateMachineNetworkSync.StateMachineNetworkSyncSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StateMachineNetworkSync.StateMachineNetworkSyncSystem"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Platform and System Integration

### StateMachineNetworkSync.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

## Relationships

- StateMachineNetworkSync - **IMPORTS** -> CGF (Runtime module namespace reference)
- StateMachineNetworkSync.StateMachineNetworkSync - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StateMachineNetworkSync.StateMachineNetworkSyncSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- StateMachineNetworkSync.StateMachineNetworkSyncSystem - **DECLARES_METHOD** -> StateMachineNetworkSync.StateMachineNetworkSyncSystem.update (Runtime class dictionary)
- StateMachineNetworkSync.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- StateMachineNetworkSync.StateMachineComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- StateMachineNetworkSync.StateMachineComponent - **DECLARES_PROPERTY** -> StateMachineNetworkSync.StateMachineComponent.replicatedActiveStateIndex (Runtime property descriptor)
- StateMachineNetworkSync.StateMachineComponent - **DECLARES_PROPERTY** -> StateMachineNetworkSync.StateMachineComponent.activeStateIndex (Runtime property descriptor)