# grinch_progression.gui.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.gui.utils
- **Objects:** 6
- **Updated:** 2026-12-02 11:00:39

## Objects

### grinch_progression.gui.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GRINCH_PROGRESSION_QUEST_PREFIX", 
    "GRINCH_TOKEN_STYLES", 
    "GRINCH_TOKEN_STYLE_BY_ID", 
    "R", 
    "absolute_import", 
    "backport", 
    "getGrinchTokenDescription", 
    "getGrinchTokenImage", 
    "getGrinchTokenName"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.utils.GRINCH_PROGRESSION_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch:progression:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.utils.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.utils.getGrinchTokenDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.utils.getGrinchTokenImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.utils.getGrinchTokenName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- grinch_progression.gui.utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)