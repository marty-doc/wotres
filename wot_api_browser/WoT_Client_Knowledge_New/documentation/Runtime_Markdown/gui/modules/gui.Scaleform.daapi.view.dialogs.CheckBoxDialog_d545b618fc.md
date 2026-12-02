# gui.Scaleform.daapi.view.dialogs.CheckBoxDialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.dialogs.CheckBoxDialog
- **Objects:** 10
- **Updated:** 2026-12-02 11:00:58

## Objects

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/dialogs/CheckBoxDialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CheckBoxDialog", 
    "ConfirmDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_callHandler", 
    "_dispose", 
    "_populate", 
    "onWindowClose", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._callHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, success, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog"
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog"
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog"
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog"
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog"
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setSettingsS", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.as_setSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog - **INHERITS** -> gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._dispose (Runtime class dictionary)