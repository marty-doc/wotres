# gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:03:13

## Objects

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/SystemMessageDialogMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "SystemMessageDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta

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

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setMessageDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setMessageDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)