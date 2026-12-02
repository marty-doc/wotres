# gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:02:48

## Objects

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ConfirmItemWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ConfirmItemWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "as_setSettingsS", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.submit (Runtime class dictionary)