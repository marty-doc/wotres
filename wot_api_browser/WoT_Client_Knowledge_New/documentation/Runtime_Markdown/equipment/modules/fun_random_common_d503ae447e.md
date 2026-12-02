# fun_random_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random_common
- **Objects:** 6
- **Updated:** 2026-12-02 10:59:56

## Objects

### fun_random_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/common/fun_random_common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "absolute_import", 
    "addArenaBonusTypesFromExtension", 
    "addArenaGuiTypesFromExtension", 
    "battle_results", 
    "constants", 
    "fun_battle_mode", 
    "fun_constants", 
    "fun_roster_config", 
    "initSquadCommonTypes", 
    "injectConsts", 
    "injectSquadConsts"
  ]
}

### fun_random_common.addArenaBonusTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extArenaBonusType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### fun_random_common.addArenaGuiTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extArenaGuiType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### fun_random_common.initSquadCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random_common.injectConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random_common.injectSquadConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- fun_random_common - **IMPORTS** -> fun_random_common.fun_battle_mode (Runtime module namespace reference)
- fun_random_common - **IMPORTS** -> fun_random_common.battle_results (Runtime module namespace reference)
- fun_random_common - **IMPORTS** -> fun_random_common.fun_roster_config (Runtime module namespace reference)
- fun_random_common - **IMPORTS** -> fun_random_common.fun_constants (Runtime module namespace reference)
- fun_random_common - **IMPORTS** -> constants (Runtime module namespace reference)