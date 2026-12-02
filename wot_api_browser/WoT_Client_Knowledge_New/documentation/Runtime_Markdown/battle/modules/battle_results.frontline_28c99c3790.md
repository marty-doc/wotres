# battle_results.frontline

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_results.frontline
- **Objects:** 5
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_results.frontline

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_results/frontline.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "ValueReplayPacker", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.frontline.ENTRY_TYPE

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

### battle_results.frontline.ValueReplayPacker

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

### battle_results.frontline.ValueReplayPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.frontline.ValueReplayPacker"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_results.frontline.ValueReplayPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.frontline.ValueReplayPacker"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

## Relationships

- battle_results.frontline.ValueReplayPacker - **DECLARES_METHOD** -> battle_results.frontline.ValueReplayPacker.unpack (Runtime class dictionary)
- battle_results.frontline.ValueReplayPacker - **DECLARES_METHOD** -> battle_results.frontline.ValueReplayPacker.pack (Runtime class dictionary)