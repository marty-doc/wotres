# grinch_progression_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression_common
- **Objects:** 3
- **Updated:** 2026-12-02 11:00:39

## Objects

### grinch_progression_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/common/grinch_progression_common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "absolute_import", 
    "getAvailableForClaimingSteps", 
    "grinch_progression_account_commands", 
    "grinch_progression_constants", 
    "isProgressionCompleted", 
    "typing"
  ]
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.getAvailableForClaimingSteps

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (activeChaptersConfig, progression, tokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Progression and Economy

### grinch_progression_common.isProgressionCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (activeChaptersConf, progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

## Relationships

- grinch_progression_common - **IMPORTS** -> grinch_progression_common.grinch_progression_account_commands (Runtime module namespace reference)
- grinch_progression_common - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression_common - **IMPORTS** -> grinch_progression_common.grinch_progression_constants (Runtime module namespace reference)