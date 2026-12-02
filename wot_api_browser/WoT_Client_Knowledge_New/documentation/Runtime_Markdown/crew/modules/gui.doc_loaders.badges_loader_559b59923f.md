# gui.doc_loaders.badges_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders.badges_loader
- **Objects:** 12
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.doc_loaders.badges_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/badges_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BadgeLayouts", 
    "BadgeTypes", 
    "CURRENT_REALM", 
    "ITEM_DEFS_PATH", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_BADGES_XML_PATH", 
    "_badges", 
    "_readBadges", 
    "absolute_import", 
    "getAvailableBadges", 
    "getSelectedByLayout", 
    "reloadAvailableBadges", 
    "resource_helper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader.BadgeLayouts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "PREFIX", 
    "SUFFIX"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader.BadgeTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLAPSIBLE", 
    "OBSOLETE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.badges_loader.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.badges_loader.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader._BADGES_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/badges.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.badges_loader._readBadges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader.getAvailableBadges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader.getSelectedByLayout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (badgesIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.badges_loader.reloadAvailableBadges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders.badges_loader.BadgeTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.doc_loaders.badges_loader - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- gui.doc_loaders.badges_loader.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.doc_loaders.badges_loader.BadgeLayouts - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)