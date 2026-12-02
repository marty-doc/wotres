# gui.Scaleform.daapi.view.meta.GoodieInfoMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.GoodieInfoMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:55

## Objects

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/GoodieInfoMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "GoodieInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.as_setInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta"
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)