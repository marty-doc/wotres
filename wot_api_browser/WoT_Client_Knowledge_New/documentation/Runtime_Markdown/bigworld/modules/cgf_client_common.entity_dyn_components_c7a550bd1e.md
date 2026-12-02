# cgf_client_common.entity_dyn_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/cgf_client_common.entity_dyn_components
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:52

## Objects

### cgf_client_common.entity_dyn_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/cgf_client_common/entity_dyn_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponentStub", 
    "IS_EDITOR", 
    "ReplicableDynamicScriptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_client_common.entity_dyn_components.DynamicScriptComponentStub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_client_common.entity_dyn_components.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_client_common.entity_dyn_components.ReplicableDynamicScriptComponent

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

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- cgf_client_common.entity_dyn_components.DynamicScriptComponentStub - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_client_common.entity_dyn_components.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- cgf_client_common.entity_dyn_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)