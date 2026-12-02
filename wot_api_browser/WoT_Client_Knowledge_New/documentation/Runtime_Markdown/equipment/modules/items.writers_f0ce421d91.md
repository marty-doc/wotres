# items.writers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.writers
- **Objects:** 1
- **Updated:** 2026-12-02 11:20:21

## Objects

### items.writers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/writers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "absolute_import", 
    "c11n_writers", 
    "chassis_writers", 
    "gun_writers", 
    "shared_writers", 
    "sound_writers"
  ]
}

## Relationships

- items.writers - **IMPORTS** -> items.writers.gun_writers (Runtime module namespace reference)
- items.writers - **IMPORTS** -> items.writers.sound_writers (Runtime module namespace reference)
- items.writers - **IMPORTS** -> items.writers.shared_writers (Runtime module namespace reference)
- items.writers - **IMPORTS** -> items.writers.chassis_writers (Runtime module namespace reference)
- items.writers - **IMPORTS** -> items.writers.c11n_writers (Runtime module namespace reference)