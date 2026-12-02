# comp7_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_common
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:29

## Objects

### comp7_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/common/comp7_common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "PREBATTLE_TYPE", 
    "absolute_import", 
    "addArenaGuiTypesFromExtension", 
    "addBattleProgressCategory", 
    "addPrebattleTypesFromExtension", 
    "comp7_battle_mode", 
    "comp7_battle_results", 
    "comp7_constants", 
    "constants", 
    "initSquadCommonTypes", 
    "injectCommonConstants", 
    "injectConsts", 
    "injectSquadConsts", 
    "items"
  ]
}

### comp7_common.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### comp7_common.addArenaGuiTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extArenaGuiType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### comp7_common.addBattleProgressCategory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extBattleProgressCategory, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### comp7_common.addPrebattleTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extPrebattleType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### comp7_common.initSquadCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_common.injectCommonConstants

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_common.injectConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_common.injectSquadConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_common - **IMPORTS** -> comp7_common.comp7_constants (Runtime module namespace reference)
- comp7_common - **IMPORTS** -> comp7_common.items (Runtime module namespace reference)
- comp7_common - **IMPORTS** -> comp7_common.comp7_battle_mode (Runtime module namespace reference)
- comp7_common - **IMPORTS** -> comp7_common.comp7_battle_results (Runtime module namespace reference)
- comp7_common - **IMPORTS** -> constants (Runtime module namespace reference)