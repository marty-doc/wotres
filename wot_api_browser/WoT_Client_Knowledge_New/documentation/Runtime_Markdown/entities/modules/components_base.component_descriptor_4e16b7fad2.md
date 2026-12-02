# components_base.component_descriptor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/components_base.component_descriptor
- **Objects:** 15
- **Updated:** 2026-12-02 10:58:48

## Objects

### components_base.component_descriptor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/components_base/component_descriptor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AutoProperty", 
    "ComponentController", 
    "ComponentDescriptor", 
    "ComponentDescriptorTyped", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.AutoProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Python API and Object Model

### components_base.component_descriptor.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ComponentDescriptor__isIterable", 
    "_ComponentDescriptor__setValue"
  ], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__isIterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, instance, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_descriptor.ComponentDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_descriptor.ComponentDescriptorTyped

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

## Relationships

- components_base.component_descriptor.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.reset (Runtime class dictionary)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.activate (Runtime class dictionary)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.addComponent (Runtime class dictionary)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.deactivate (Runtime class dictionary)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.registerComponent (Runtime class dictionary)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.removeComponent (Runtime class dictionary)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.destroy (Runtime class dictionary)
- components_base.component_descriptor.ComponentController - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentController.touchDescriptor (Runtime class dictionary)
- components_base.component_descriptor.ComponentDescriptorTyped - **INHERITS** -> components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- components_base.component_descriptor.ComponentDescriptor - **INHERITS** -> components_base.auto_properties.AutoProperty (Runtime class __bases__)
- components_base.component_descriptor.ComponentDescriptor - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__isIterable (Runtime class dictionary)
- components_base.component_descriptor.ComponentDescriptor - **DECLARES_METHOD** -> components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__setValue (Runtime class dictionary)
- components_base.component_descriptor.AutoProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)