# comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:00

## Objects

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/battle/shared/premature_leave.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AsyncReturn", 
    "BigWorld", 
    "DialogButtons", 
    "R", 
    "_DIMMER_ALPHA", 
    "absolute_import", 
    "showComp7LeaverAliveWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.R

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

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave._DIMMER_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.showComp7LeaverAliveWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave - **IMPORTS** -> BigWorld (Runtime module namespace reference)