# components_base.component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/components_base.component
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:48

## Objects

### components_base.component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/components_base/component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AutoPropertyInitMetaclass", 
    "Component", 
    "absolute_import", 
    "with_metaclass"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component.AutoPropertyInitMetaclass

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

### components_base.component.Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component.Component.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component.Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component.Component.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component.Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.component.Component.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "components_base.component.Component"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### components_base.component.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

## Relationships

- components_base.component.AutoPropertyInitMetaclass - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- components_base.component.Component - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- components_base.component.Component - **DECLARES_METHOD** -> components_base.component.Component.activate (Runtime class dictionary)
- components_base.component.Component - **DECLARES_METHOD** -> components_base.component.Component.deactivate (Runtime class dictionary)
- components_base.component.Component - **DECLARES_METHOD** -> components_base.component.Component.destroy (Runtime class dictionary)