# vehicle_appearance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/vehicle_appearance
- **Objects:** 1
- **Updated:** 2026-12-02 11:23:17

## Objects

### vehicle_appearance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/vehicle_appearance/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "common_tank_appearance", 
    "component", 
    "constants", 
    "systems"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicle_appearance - **IMPORTS** -> vehicle_appearance.systems (Runtime module namespace reference)
- vehicle_appearance - **IMPORTS** -> vehicle_appearance.common_tank_appearance (Runtime module namespace reference)
- vehicle_appearance - **IMPORTS** -> vehicle_appearance.component (Runtime module namespace reference)
- vehicle_appearance - **IMPORTS** -> vehicle_appearance.constants (Runtime module namespace reference)