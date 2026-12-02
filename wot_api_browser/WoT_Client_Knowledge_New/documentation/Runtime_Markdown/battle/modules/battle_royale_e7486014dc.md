# battle_royale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_royale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "SM_TYPES", 
    "SYS_MESSAGE_TYPE", 
    "abilities", 
    "absolute_import", 
    "cgf_components", 
    "gui", 
    "initProgression", 
    "input_profiles", 
    "mechanics", 
    "messenger", 
    "notification", 
    "registerSystemMessagesTypes", 
    "skeletons"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.initProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_royale.registerSystemMessagesTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- battle_royale - **IMPORTS** -> battle_royale.mechanics (Runtime module namespace reference)
- battle_royale - **IMPORTS** -> battle_royale.cgf_components (Runtime module namespace reference)
- battle_royale - **IMPORTS** -> battle_royale.abilities (Runtime module namespace reference)
- battle_royale - **IMPORTS** -> battle_royale.input_profiles (Runtime module namespace reference)
- battle_royale - **IMPORTS** -> battle_royale.messenger (Runtime module namespace reference)
- battle_royale - **IMPORTS** -> battle_royale.gui (Runtime module namespace reference)
- battle_royale - **IMPORTS** -> battle_royale.notification (Runtime module namespace reference)
- battle_royale - **IMPORTS** -> battle_royale.skeletons (Runtime module namespace reference)