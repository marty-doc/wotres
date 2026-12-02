# battle_modifiers_ext.modification_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_ext.modification_cache
- **Objects:** 2
- **Updated:** 2026-12-02 10:57:30

## Objects

### battle_modifiers_ext.modification_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "absolute_import", 
    "constants_modifications", 
    "init", 
    "modification_cache", 
    "vehicle_modifications"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.modification_cache.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battle_modifiers_ext.modification_cache - **IMPORTS** -> battle_modifiers_ext.modification_cache.vehicle_modifications (Runtime module namespace reference)
- battle_modifiers_ext.modification_cache - **IMPORTS** -> battle_modifiers_ext.modification_cache.constants_modifications (Runtime module namespace reference)
- battle_modifiers_ext.modification_cache - **IMPORTS** -> battle_modifiers_ext.modification_cache.modification_cache (Runtime module namespace reference)