# cgf_script.entity_dyn_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/cgf_script.entity_dyn_components
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:58

## Objects

### cgf_script.entity_dyn_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_script/entity_dyn_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BWEntitiyComponentTracker", 
    "absolute_import", 
    "processCreateDynamicComponent", 
    "processDestroyDynamicComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_script.entity_dyn_components.BWEntitiyComponentTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_script.entity_dyn_components.BWEntitiyComponentTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_script.entity_dyn_components.BWEntitiyComponentTracker"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_script.entity_dyn_components.processCreateDynamicComponent

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

processCreateDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### cgf_script.entity_dyn_components.processDestroyDynamicComponent

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

processDestroyDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

## Relationships

- cgf_script.entity_dyn_components.BWEntitiyComponentTracker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_script.entity_dyn_components.BWEntitiyComponentTracker - **DECLARES_METHOD** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_script.entity_dyn_components.BWEntitiyComponentTracker - **DECLARES_METHOD** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentCreated (Runtime class dictionary)