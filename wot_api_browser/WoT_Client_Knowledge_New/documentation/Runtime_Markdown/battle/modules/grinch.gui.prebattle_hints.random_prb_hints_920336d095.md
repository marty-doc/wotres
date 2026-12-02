# grinch.gui.prebattle_hints.random_prb_hints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.prebattle_hints.random_prb_hints
- **Objects:** 11
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prebattle_hints.random_prb_hints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prebattle_hints/random_prb_hints.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GrinchPrbRandomHintManager", 
    "R", 
    "_createHtmlTextWithDescr", 
    "_makeImgPath", 
    "absolute_import", 
    "backport", 
    "makeHtmlString", 
    "random"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillPrbHintTexts", 
    "_fillPrbImgs", 
    "getHintImagePath", 
    "getHintText", 
    "incrementIndexes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbHintTexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbImgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.incrementIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.prebattle_hints.random_prb_hints.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.prebattle_hints.random_prb_hints._createHtmlTextWithDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (title, descrTxt)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prebattle_hints.random_prb_hints._makeImgPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### grinch.gui.prebattle_hints.random_prb_hints.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- grinch.gui.prebattle_hints.random_prb_hints - **IMPORTS** -> random (Runtime module namespace reference)
- grinch.gui.prebattle_hints.random_prb_hints - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintText (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintImagePath (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.incrementIndexes (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbImgs (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbHintTexts (Runtime class dictionary)