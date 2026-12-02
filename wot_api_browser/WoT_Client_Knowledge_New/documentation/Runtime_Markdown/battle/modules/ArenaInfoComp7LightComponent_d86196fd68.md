# ArenaInfoComp7LightComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaInfoComp7LightComponent
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaInfoComp7LightComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/ArenaInfoComp7LightComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ArenaInfoComp7BaseComponent", 
    "ArenaInfoComp7LightComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7LightComponent.ArenaInfoComp7BaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7LightComponent.ArenaInfoComp7LightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- ArenaInfoComp7LightComponent.ArenaInfoComp7LightComponent - **INHERITS** -> ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent (Runtime class __bases__)
- ArenaInfoComp7LightComponent.ArenaInfoComp7BaseComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)