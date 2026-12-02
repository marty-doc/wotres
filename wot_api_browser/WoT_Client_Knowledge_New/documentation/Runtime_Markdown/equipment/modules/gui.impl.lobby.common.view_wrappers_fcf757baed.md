# gui.impl.lobby.common.view_wrappers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.common.view_wrappers
- **Objects:** 4
- **Updated:** 2026-12-02 11:11:12

## Objects

### gui.impl.lobby.common.view_wrappers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/view_wrappers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "R", 
    "backport", 
    "createBackportTooltipDecorator", 
    "wraps"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.view_wrappers.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration

### gui.impl.lobby.common.view_wrappers.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.lobby.common.view_wrappers.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.common.view_wrappers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)