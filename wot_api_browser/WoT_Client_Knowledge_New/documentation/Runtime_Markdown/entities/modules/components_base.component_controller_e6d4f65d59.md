# components_base.component_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/components_base.component_controller
- **Objects:** 12
- **Updated:** 2026-12-02 10:58:48

## Objects

### components_base.component_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/components_base/component_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AutoPropertyInitMetaclass", 
    "ComponentController", 
    "absolute_import", 
    "typing", 
    "with_metaclass"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.AutoPropertyInitMetaclass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

### components_base.component_controller.ComponentController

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

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component_controller.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component_controller.ComponentController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.component_controller.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

## Relationships

- components_base.component_controller.AutoPropertyInitMetaclass - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- components_base.component_controller.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.reset (Runtime class dictionary)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.activate (Runtime class dictionary)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.addComponent (Runtime class dictionary)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.deactivate (Runtime class dictionary)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.registerComponent (Runtime class dictionary)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.removeComponent (Runtime class dictionary)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.destroy (Runtime class dictionary)
- components_base.component_controller.ComponentController - **DECLARES_METHOD** -> components_base.component_controller.ComponentController.touchDescriptor (Runtime class dictionary)
- components_base.component_controller - **IMPORTS** -> typing (Runtime module namespace reference)