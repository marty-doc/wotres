# gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta
- **Objects:** 6
- **Updated:** 2026-12-02 11:02:42

## Objects

### gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/AwardWindowsBaseMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "AwardWindowsBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta.as_setDataS (Runtime class dictionary)