# cgf_demo.test_replicable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_demo.test_replicable
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_demo.test_replicable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_demo/test_replicable.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "DEMO_CATEGORY", 
    "Math", 
    "TestReplicableComponentDescriptor", 
    "absolute_import"
  ]
}

### cgf_demo.test_replicable.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### cgf_demo.test_replicable.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_demo.test_replicable.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_demo.test_replicable.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_demo.test_replicable.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_demo.test_replicable.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_demo.test_replicable.DEMO_CATEGORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Demo Components

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### cgf_demo.test_replicable.TestReplicableComponentDescriptor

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

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_demo.test_replicable.TestReplicableComponentDescriptor.assetIndex

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_demo.test_replicable.TestReplicableComponentDescriptor.assets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableFloat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableInt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableStringList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableVector3

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, XML and Game Configuration

## Relationships

- cgf_demo.test_replicable.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_demo.test_replicable.ComponentProperty - **DECLARES_PROPERTY** -> cgf_demo.test_replicable.ComponentProperty.index (Runtime property descriptor)
- cgf_demo.test_replicable.ComponentProperty - **DECLARES_PROPERTY** -> cgf_demo.test_replicable.ComponentProperty.name (Runtime property descriptor)
- cgf_demo.test_replicable.ComponentProperty - **DECLARES_METHOD** -> cgf_demo.test_replicable.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_demo.test_replicable.ComponentProperty - **DECLARES_PROPERTY** -> cgf_demo.test_replicable.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_demo.test_replicable.ComponentProperty - **DECLARES_PROPERTY** -> cgf_demo.test_replicable.ComponentProperty.metadata (Runtime property descriptor)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableVector3 (Runtime class dictionary)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor.assets (Runtime class dictionary)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableString (Runtime class dictionary)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableFloat (Runtime class dictionary)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableStringList (Runtime class dictionary)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor.replicableInt (Runtime class dictionary)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor - **DECLARES_METHOD** -> cgf_demo.test_replicable.TestReplicableComponentDescriptor.assetIndex (Runtime class dictionary)
- cgf_demo.test_replicable - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_demo.test_replicable - **IMPORTS** -> Math (Runtime module namespace reference)