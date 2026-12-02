# gui.Scaleform.daapi.view.dialogs.SystemMessageDialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.dialogs.SystemMessageDialog
- **Objects:** 8
- **Updated:** 2026-12-02 11:00:59

## Objects

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageDialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "SystemMessageDialog", 
    "SystemMessageDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setMessageDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setMessageDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setMessageDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog - **INHERITS** -> gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._dispose (Runtime class dictionary)