# battleground.component_loading

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.component_loading
- **Objects:** 24
- **Updated:** 2026-12-02 10:57:49

## Objects

### battleground.component_loading

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/component_loading.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "ComponentController", 
    "ComponentDescriptorTyped", 
    "CompositeLoaderMixin", 
    "ISelfAssembler", 
    "Loader", 
    "_processLoadedList", 
    "absolute_import", 
    "functools", 
    "loadComponentSystem", 
    "loadResourceMapping", 
    "stricted_loading", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.component_loading.ComponentDescriptorTyped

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.component_loading.CompositeLoaderMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CompositeLoaderMixin__invoke", 
    "_piecesNum", 
    "appendPiece", 
    "prepareCompositeLoader"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.CompositeLoaderMixin._CompositeLoaderMixin__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.CompositeLoaderMixin._piecesNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.CompositeLoaderMixin.appendPiece

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.CompositeLoaderMixin.prepareCompositeLoader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ISelfAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.ISelfAssembler.assembleOnLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.component_loading.ISelfAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading.Loader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battleground.component_loading._processLoadedList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentSystemWeak, callback, resourceMapping, resourceList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battleground.component_loading.loadComponentSystem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battleground.component_loading.loadResourceMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceMapping, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### battleground.component_loading.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.component_loading.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- battleground.component_loading.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.reset (Runtime class dictionary)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.activate (Runtime class dictionary)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.addComponent (Runtime class dictionary)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.deactivate (Runtime class dictionary)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.registerComponent (Runtime class dictionary)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.removeComponent (Runtime class dictionary)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.destroy (Runtime class dictionary)
- battleground.component_loading.ComponentController - **DECLARES_METHOD** -> battleground.component_loading.ComponentController.touchDescriptor (Runtime class dictionary)
- battleground.component_loading - **IMPORTS** -> vehicle_systems.stricted_loading (Runtime module namespace reference)
- battleground.component_loading.ISelfAssembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.component_loading.ISelfAssembler - **DECLARES_METHOD** -> battleground.component_loading.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.component_loading - **IMPORTS** -> weakref (Runtime module namespace reference)
- battleground.component_loading.ComponentDescriptorTyped - **INHERITS** -> components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- battleground.component_loading.CompositeLoaderMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.component_loading.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.component_loading.CompositeLoaderMixin._CompositeLoaderMixin__invoke (Runtime class dictionary)
- battleground.component_loading.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.component_loading.CompositeLoaderMixin._piecesNum (Runtime class dictionary)
- battleground.component_loading.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.component_loading.CompositeLoaderMixin.appendPiece (Runtime class dictionary)
- battleground.component_loading.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.component_loading.CompositeLoaderMixin.prepareCompositeLoader (Runtime class dictionary)
- battleground.component_loading.Loader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.component_loading - **IMPORTS** -> functools (Runtime module namespace reference)
- battleground.component_loading - **IMPORTS** -> BigWorld (Runtime module namespace reference)