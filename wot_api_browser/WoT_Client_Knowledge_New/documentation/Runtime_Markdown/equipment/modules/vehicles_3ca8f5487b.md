# vehicles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles
- **Objects:** 1
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "components", 
    "entities", 
    "mechanics", 
    "parts"
  ]
}

**Additional Topics:** Vehicles

## Relationships

- vehicles - **IMPORTS** -> vehicles.mechanics (Runtime module namespace reference)
- vehicles - **IMPORTS** -> vehicles.parts (Runtime module namespace reference)
- vehicles - **IMPORTS** -> vehicles.components (Runtime module namespace reference)
- vehicles - **IMPORTS** -> vehicles.entities (Runtime module namespace reference)