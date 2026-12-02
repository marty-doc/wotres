# gui.Scaleform.daapi.view.meta.SimpleDialogMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.SimpleDialogMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:03:10

## Objects

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/SimpleDialogMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setButtonEnablingS", 
    "as_setButtonFocusS", 
    "as_setButtonsS", 
    "as_setTextS", 
    "as_setTitleS", 
    "onButtonClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonEnablingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonFocusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonEnablingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonFocusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonsS (Runtime class dictionary)