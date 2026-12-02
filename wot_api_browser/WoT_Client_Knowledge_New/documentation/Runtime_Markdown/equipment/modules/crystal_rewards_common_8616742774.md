# crystal_rewards_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/crystal_rewards_common
- **Objects:** 3
- **Updated:** 2026-12-02 10:58:49

## Objects

### crystal_rewards_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/crystal_rewards_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "SoftException", 
    "absolute_import", 
    "readCrystalRewards"
  ]
}

**Additional Topics:** Progression and Economy

### crystal_rewards_common.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Progression and Economy

### crystal_rewards_common.readCrystalRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

## Relationships

- crystal_rewards_common.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)