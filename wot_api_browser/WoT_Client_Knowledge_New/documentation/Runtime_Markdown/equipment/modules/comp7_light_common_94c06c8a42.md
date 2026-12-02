# comp7_light_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light_common
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:48

## Objects

### comp7_light_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/common/comp7_light_common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "addArenaGuiTypesFromExtension", 
    "addClientUnitCmd", 
    "addInvitationTypes", 
    "addPrebattleTypesFromExtension", 
    "addRosterTypes", 
    "battle_results", 
    "comp7_light_constants", 
    "constants", 
    "injectCommonConstants", 
    "injectConsts", 
    "injectSquadConsts", 
    "items"
  ]
}

### comp7_light_common.addArenaGuiTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extArenaGuiType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### comp7_light_common.addClientUnitCmd

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extClientUnitCmd, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### comp7_light_common.addInvitationTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extInvitationType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light_common.addPrebattleTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extPrebattleType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### comp7_light_common.addRosterTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extRosterType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking

### comp7_light_common.injectCommonConstants

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light_common.injectConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light_common.injectSquadConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_light_common - **IMPORTS** -> comp7_light_common.items (Runtime module namespace reference)
- comp7_light_common - **IMPORTS** -> comp7_light_constants (Runtime module namespace reference)
- comp7_light_common - **IMPORTS** -> comp7_light_common.battle_results (Runtime module namespace reference)
- comp7_light_common - **IMPORTS** -> constants (Runtime module namespace reference)