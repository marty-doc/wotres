# gui.doc_loaders.prebattle_tips_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.doc_loaders.prebattle_tips_loader
- **Objects:** 10
- **Updated:** 2026-12-02 11:04:58

## Objects

### gui.doc_loaders.prebattle_tips_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/prebattle_tips_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT_GROUP", 
    "DEFAULT_STATUS", 
    "MECHANIC_KEY_BY_NAME", 
    "_OPTIONAL_FILTER_FLAGS", 
    "_PREBATTLE_TIPS_XML_PATH", 
    "_PRECEDING_DEFAULT_SHOW_TIMES", 
    "_preBattleTipsConfig", 
    "_readMechanicsData", 
    "_readPossibleValues", 
    "_readPreBattleTips", 
    "_readPrecedingData", 
    "absolute_import", 
    "getPreBattleTipsConfig", 
    "resource_helper"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader.DEFAULT_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

all

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader.DEFAULT_STATUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

payAttention

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader._PREBATTLE_TIPS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/prebattle_tips.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.prebattle_tips_loader._PRECEDING_DEFAULT_SHOW_TIMES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader._readMechanicsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader._readPossibleValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filterSection, key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader._readPreBattleTips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader._readPrecedingData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.prebattle_tips_loader.getPreBattleTipsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.doc_loaders.prebattle_tips_loader - **IMPORTS** -> resource_helper (Runtime module namespace reference)