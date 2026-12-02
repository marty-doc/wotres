# lootboxes_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/lootboxes_common
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:42

## Objects

### lootboxes_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/lootboxes_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LOOTBOX_TOKEN_PREFIX", 
    "REROLL_STOP_TOKEN_PREFIX", 
    "SoftException", 
    "absolute_import", 
    "isLootboxToken", 
    "makeLootboxID", 
    "makeLootboxTokenID", 
    "makeStopRerollTokenID"
  ]
}

### lootboxes_common.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### lootboxes_common.REROLL_STOP_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reroll_stop:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### lootboxes_common.SoftException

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

**Additional Topics:** Logging and Diagnostics

### lootboxes_common.isLootboxToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### lootboxes_common.makeLootboxID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### lootboxes_common.makeLootboxTokenID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boxID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### lootboxes_common.makeStopRerollTokenID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boxID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- lootboxes_common.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)