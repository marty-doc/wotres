# TestReplicableComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/TestReplicableComponent
- **Objects:** 22
- **Updated:** 2026-12-02 10:57:07

## Objects

### TestReplicableComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TestReplicableComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "DisplayReplicableValuesSystem", 
    "Event", 
    "GameplayDebug", 
    "GenericComponents", 
    "ReplicableDynamicScriptComponent", 
    "TestReplicableComponent", 
    "TestReplicableComponentDescriptor", 
    "absolute_import", 
    "registerReplicableComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.DisplayReplicableValuesSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Reactions", 
    "ReplicableAdded", 
    "ReplicableIterate", 
    "_DisplayReplicableValuesSystem__onReplicationDone", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### TestReplicableComponent.DisplayReplicableValuesSystem._DisplayReplicableValuesSystem__onReplicationDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev, new)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.DisplayReplicableValuesSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### TestReplicableComponent.DisplayReplicableValuesSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.DisplayReplicableValuesSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### TestReplicableComponent.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### TestReplicableComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### TestReplicableComponent.ReplicableDynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.TestReplicableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "assetIndex", 
    "assets", 
    "replicableFloat", 
    "replicableInt", 
    "replicableString", 
    "replicableStringList", 
    "replicableVector3", 
    "set_replicableFloat", 
    "set_replicableInt", 
    "set_replicableString", 
    "set_replicableStringList", 
    "set_replicableVector3"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.TestReplicableComponent.set_replicableFloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, old)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.TestReplicableComponent.set_replicableInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, old)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.TestReplicableComponent.set_replicableString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, old)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.TestReplicableComponent.set_replicableStringList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, old)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.TestReplicableComponent.set_replicableVector3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, old)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TestReplicableComponent.TestReplicableComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "assetIndex", 
    "assets", 
    "category", 
    "editorTitle", 
    "replicableFloat", 
    "replicableInt", 
    "replicableString", 
    "replicableStringList", 
    "replicableVector3"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.TestReplicableComponentDescriptor.assetIndex

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.TestReplicableComponentDescriptor.assets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.TestReplicableComponentDescriptor.replicableFloat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.TestReplicableComponentDescriptor.replicableInt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.TestReplicableComponentDescriptor.replicableString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.TestReplicableComponentDescriptor.replicableStringList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.TestReplicableComponentDescriptor.replicableVector3

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TestReplicableComponent.TestReplicableComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### TestReplicableComponent.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- TestReplicableComponent.TestReplicableComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TestReplicableComponent.TestReplicableComponent - **INHERITS** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor (Runtime class __bases__)
- TestReplicableComponent.TestReplicableComponent - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponent.set_replicableFloat (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponent.set_replicableString (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponent.set_replicableInt (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponent.set_replicableStringList (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponent.set_replicableVector3 (Runtime class dictionary)
- TestReplicableComponent - **IMPORTS** -> GameplayDebug (Runtime module namespace reference)
- TestReplicableComponent.TestReplicableComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TestReplicableComponent.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponentDescriptor.replicableVector3 (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponentDescriptor.assets (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponentDescriptor.replicableString (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponentDescriptor.replicableFloat (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponentDescriptor.replicableStringList (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponentDescriptor.replicableInt (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> TestReplicableComponent.TestReplicableComponentDescriptor.assetIndex (Runtime class dictionary)
- TestReplicableComponent.DisplayReplicableValuesSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- TestReplicableComponent.DisplayReplicableValuesSystem - **DECLARES_METHOD** -> TestReplicableComponent.DisplayReplicableValuesSystem.update (Runtime class dictionary)
- TestReplicableComponent.DisplayReplicableValuesSystem - **DECLARES_METHOD** -> TestReplicableComponent.DisplayReplicableValuesSystem._DisplayReplicableValuesSystem__onReplicationDone (Runtime class dictionary)
- TestReplicableComponent.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- TestReplicableComponent - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- TestReplicableComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- TestReplicableComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- TestReplicableComponent.Event - **DECLARES_METHOD** -> TestReplicableComponent.Event.clear (Runtime class dictionary)