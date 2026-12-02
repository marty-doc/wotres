# battle_results.battle_royale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_results.battle_royale
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_results.battle_royale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_results/battle_royale.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "MergeDictPacker", 
    "ValueReplayPacker", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_royale.ENTRY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_royale.MergeDictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_royale.MergeDictPacker.merge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_royale.MergeDictPacker.meta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_royale.MergeDictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_royale.MergeDictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_royale.ValueReplayPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_results.battle_royale.ValueReplayPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_royale.ValueReplayPacker"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_results.battle_royale.ValueReplayPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_royale.ValueReplayPacker"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

## Relationships

- battle_results.battle_royale.ValueReplayPacker - **DECLARES_METHOD** -> battle_results.battle_royale.ValueReplayPacker.unpack (Runtime class dictionary)
- battle_results.battle_royale.ValueReplayPacker - **DECLARES_METHOD** -> battle_results.battle_royale.ValueReplayPacker.pack (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results.battle_royale.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_royale.MergeDictPacker.merge (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_royale.MergeDictPacker.meta (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_royale.MergeDictPacker.unpack (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_royale.MergeDictPacker.pack (Runtime class dictionary)