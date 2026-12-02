# items.writers.gun_writers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.writers.gun_writers
- **Objects:** 2
- **Updated:** 2026-12-02 11:20:22

## Objects

### items.writers.gun_writers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/writers/gun_writers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_xml", 
    "absolute_import", 
    "shared_writers", 
    "writeRecoilEffect"
  ]
}

### items.writers.gun_writers.writeRecoilEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

## Relationships

- items.writers.gun_writers - **IMPORTS** -> items.writers.shared_writers (Runtime module namespace reference)
- items.writers.gun_writers - **IMPORTS** -> items._xml (Runtime module namespace reference)