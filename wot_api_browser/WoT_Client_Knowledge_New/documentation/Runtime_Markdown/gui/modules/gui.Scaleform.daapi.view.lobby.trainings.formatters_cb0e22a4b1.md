# gui.Scaleform.daapi.view.lobby.trainings.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings.formatters
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:18

## Objects

### gui.Scaleform.daapi.view.lobby.trainings.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "R", 
    "absolute_import", 
    "backport", 
    "getArenaSubTypeName", 
    "getArenaSubTypeString", 
    "getPlayerStateString", 
    "getRoundLenString", 
    "getTrainingRoomTitle"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.formatters.R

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

### gui.Scaleform.daapi.view.lobby.trainings.formatters.getArenaSubTypeName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.formatters.getArenaSubTypeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.formatters.getPlayerStateString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.formatters.getRoundLenString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roundLength)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.formatters.getTrainingRoomTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)