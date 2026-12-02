# messenger.gui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui
- **Objects:** 3
- **Updated:** 2026-12-02 11:21:46

## Objects

### messenger.gui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MESSENGER_SCOPE", 
    "Scaleform", 
    "absolute_import", 
    "entry_decorator", 
    "events_dispatcher", 
    "gameface", 
    "interfaces", 
    "setGUIEntries"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.setGUIEntries

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (decorator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.gui - **IMPORTS** -> messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui - **IMPORTS** -> messenger.gui.gameface (Runtime module namespace reference)
- messenger.gui - **IMPORTS** -> messenger.gui.Scaleform (Runtime module namespace reference)
- messenger.gui - **IMPORTS** -> messenger.gui.entry_decorator (Runtime module namespace reference)
- messenger.gui - **IMPORTS** -> messenger.gui.interfaces (Runtime module namespace reference)
- messenger.gui.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)