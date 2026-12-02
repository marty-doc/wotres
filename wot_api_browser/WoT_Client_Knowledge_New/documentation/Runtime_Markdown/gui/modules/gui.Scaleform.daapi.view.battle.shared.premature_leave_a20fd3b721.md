# gui.Scaleform.daapi.view.battle.shared.premature_leave

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.premature_leave
- **Objects:** 16
- **Updated:** 2026-12-02 11:00:51

## Objects

### gui.Scaleform.daapi.view.battle.shared.premature_leave

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/premature_leave.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AsyncReturn", 
    "DialogButtons", 
    "R", 
    "_DIMMER_ALPHA", 
    "_PREMATURE_LEAVE_DIALOG_ID", 
    "absolute_import", 
    "closeDialogTemplate", 
    "closeDialogWindow", 
    "showCancellationDialogWindow", 
    "showDialogWindow", 
    "showExitWindow", 
    "showLeaverAliveWindow", 
    "showLeaverReplayWindow", 
    "showResDialogWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn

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

### gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons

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

### gui.Scaleform.daapi.view.battle.shared.premature_leave.R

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

### gui.Scaleform.daapi.view.battle.shared.premature_leave._DIMMER_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave._PREMATURE_LEAVE_DIALOG_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PREMATURE_LEAVE_DIALOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.closeDialogTemplate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.closeDialogWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.showCancellationDialogWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.showDialogWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.showExitWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.showLeaverAliveWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.showLeaverReplayWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.showResDialogWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)