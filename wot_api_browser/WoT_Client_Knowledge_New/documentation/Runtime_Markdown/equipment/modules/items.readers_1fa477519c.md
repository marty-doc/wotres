# items.readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.readers
- **Objects:** 3
- **Updated:** 2026-12-02 11:20:14

## Objects

### items.readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "HAS_DEV_RESOURCES", 
    "absolute_import", 
    "c11n_readers", 
    "chassis_readers", 
    "crewBooks_readers", 
    "crewSkins_readers", 
    "gun_readers", 
    "json_vehicle_reader", 
    "perks_readers", 
    "prefab_effects_readers", 
    "shared_readers", 
    "skills_readers", 
    "sound_readers", 
    "tankmen_readers"
  ]
}

### items.readers.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration

### items.readers.json_vehicle_reader

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Vehicles

## Relationships

- items.readers - **IMPORTS** -> items.readers.perks_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.shared_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.gun_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.crewSkins_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.skills_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.chassis_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.crewBooks_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.tankmen_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.c11n_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.sound_readers (Runtime module namespace reference)
- items.readers - **IMPORTS** -> items.readers.prefab_effects_readers (Runtime module namespace reference)