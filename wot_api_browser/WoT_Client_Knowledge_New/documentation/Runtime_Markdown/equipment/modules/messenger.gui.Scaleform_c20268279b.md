# messenger.gui.Scaleform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.Scaleform
- **Objects:** 2
- **Updated:** 2026-12-02 11:21:46

## Objects

### messenger.gui.Scaleform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BTMS_COMMANDS", 
    "FILL_COLORS", 
    "absolute_import", 
    "battle_entry", 
    "channels", 
    "data", 
    "enumerations", 
    "lobby_entry", 
    "meta", 
    "view"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.FILL_COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.gui.Scaleform - **IMPORTS** -> messenger.gui.Scaleform.channels (Runtime module namespace reference)
- messenger.gui.Scaleform - **IMPORTS** -> messenger.gui.Scaleform.battle_entry (Runtime module namespace reference)
- messenger.gui.Scaleform - **IMPORTS** -> messenger.gui.Scaleform.lobby_entry (Runtime module namespace reference)
- messenger.gui.Scaleform - **IMPORTS** -> enumerations (Runtime module namespace reference)
- messenger.gui.Scaleform - **IMPORTS** -> messenger.gui.Scaleform.meta (Runtime module namespace reference)
- messenger.gui.Scaleform.FILL_COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform - **IMPORTS** -> messenger.gui.Scaleform.data (Runtime module namespace reference)
- messenger.gui.Scaleform - **IMPORTS** -> messenger.gui.Scaleform.view (Runtime module namespace reference)