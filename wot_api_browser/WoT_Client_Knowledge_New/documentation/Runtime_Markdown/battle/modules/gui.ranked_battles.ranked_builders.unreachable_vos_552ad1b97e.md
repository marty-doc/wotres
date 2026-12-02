# gui.ranked_battles.ranked_builders.unreachable_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_builders.unreachable_vos
- **Objects:** 5
- **Updated:** 2026-12-02 11:15:55

## Objects

### gui.ranked_battles.ranked_builders.unreachable_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_builders/unreachable_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "R", 
    "backport", 
    "getRankedMainSeasonOnHeader", 
    "getUnreachableVO", 
    "int2roman", 
    "text_styles"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.unreachable_vos.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.unreachable_vos.getRankedMainSeasonOnHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.unreachable_vos.getUnreachableVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season, minLevel, maxLevel, isAvailableForBuy, isAvailableForRestore)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.unreachable_vos.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_builders.unreachable_vos - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.unreachable_vos - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)