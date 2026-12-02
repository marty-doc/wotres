# components_base.auto_properties

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/components_base.auto_properties
- **Objects:** 5
- **Updated:** 2026-12-02 10:58:48

## Objects

### components_base.auto_properties

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/components_base/auto_properties.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AutoProperty", 
    "AutoPropertyInitMetaclass", 
    "LinkDescriptor", 
    "TypedProperty"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.auto_properties.AutoProperty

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

**Additional Topics:** Equipment and Consumables, User Interface

### components_base.auto_properties.AutoPropertyInitMetaclass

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

### components_base.auto_properties.LinkDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### components_base.auto_properties.TypedProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- components_base.auto_properties.AutoPropertyInitMetaclass - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- components_base.auto_properties.LinkDescriptor - **INHERITS** -> components_base.auto_properties.AutoProperty (Runtime class __bases__)
- components_base.auto_properties.TypedProperty - **INHERITS** -> components_base.auto_properties.AutoProperty (Runtime class __bases__)
- components_base.auto_properties.AutoProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)