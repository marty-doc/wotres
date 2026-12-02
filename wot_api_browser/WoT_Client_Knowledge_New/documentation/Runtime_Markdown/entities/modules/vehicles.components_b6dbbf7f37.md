# vehicles.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicles.components
- **Objects:** 1
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicles.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/components/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "component_events", 
    "component_interfaces", 
    "component_wrappers", 
    "vehicle_component", 
    "vehicle_prefabs"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- vehicles.components - **IMPORTS** -> vehicles.components.component_wrappers (Runtime module namespace reference)
- vehicles.components - **IMPORTS** -> vehicles.components.component_events (Runtime module namespace reference)
- vehicles.components - **IMPORTS** -> vehicles.components.component_interfaces (Runtime module namespace reference)
- vehicles.components - **IMPORTS** -> vehicles.components.vehicle_component (Runtime module namespace reference)
- vehicles.components - **IMPORTS** -> vehicles.components.vehicle_prefabs (Runtime module namespace reference)