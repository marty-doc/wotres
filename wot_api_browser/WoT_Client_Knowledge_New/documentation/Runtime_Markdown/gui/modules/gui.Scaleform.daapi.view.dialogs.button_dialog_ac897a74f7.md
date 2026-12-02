# gui.Scaleform.daapi.view.dialogs.button_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.dialogs.button_dialog
- **Objects:** 12
- **Updated:** 2026-12-02 11:00:59

## Objects

### gui.Scaleform.daapi.view.dialogs.button_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/dialogs/button_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ButtonDialog", 
    "SimpleDialog", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_callHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
  ]
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog._callHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleDialog__setMessage", 
    "_callHandler", 
    "_dispose", 
    "_populate", 
    "_timerCallback", 
    "getCurrentScope", 
    "onButtonClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._SimpleDialog__setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._callHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._timerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog"
}

## Relationships

- gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **INHERITS** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._SimpleDialog__setMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._timerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onWindowClose (Runtime class dictionary)