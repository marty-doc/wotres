# gui.Scaleform.daapi.view.meta.SimpleWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.SimpleWindowMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:03:10

## Objects

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/SimpleWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "SimpleWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setButtonsS", 
    "as_setImageS", 
    "as_setTextS", 
    "as_setWindowTitleS", 
    "onBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setButtonsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonsList, align, btnWidth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setImageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgPath, imgBottomMargin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, descrition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setWindowTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.onBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setImageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.onBtnClick (Runtime class dictionary)