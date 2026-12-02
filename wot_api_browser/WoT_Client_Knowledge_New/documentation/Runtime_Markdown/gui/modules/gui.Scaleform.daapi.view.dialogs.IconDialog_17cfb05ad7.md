# gui.Scaleform.daapi.view.dialogs.IconDialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.dialogs.IconDialog
- **Objects:** 6
- **Updated:** 2026-12-02 11:00:59

## Objects

### gui.Scaleform.daapi.view.dialogs.IconDialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/dialogs/IconDialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IconDialog", 
    "IconDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog"
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog"
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setIconS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta.as_setIconS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog - **INHERITS** -> gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta.as_setIconS (Runtime class dictionary)