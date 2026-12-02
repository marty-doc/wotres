# gui.Scaleform.daapi.view.meta.ConfirmDialogMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ConfirmDialogMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:48

## Objects

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ConfirmDialogMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta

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

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.as_setSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.submit (Runtime class dictionary)