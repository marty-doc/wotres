# gui.Scaleform.daapi.view.lobby.techtree.event_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.techtree.event_helpers
- **Objects:** 6
- **Updated:** 2026-12-02 11:02:14

## Objects

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/techtree/event_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "R", 
    "TechTreeFormatters", 
    "absolute_import", 
    "backport", 
    "getTimeStructInLocal"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TechTreeFormatters__getDateTimeText", 
    "getActionInfoStr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters._TechTreeFormatters__getDateTimeText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters"
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters.getActionInfoStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (title, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters"
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.getTimeStructInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.event_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters.getActionInfoStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters._TechTreeFormatters__getDateTimeText (Runtime class dictionary)