# gui.Scaleform.daapi.view.meta.EULAMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.EULAMeta
- **Objects:** 9
- **Updated:** 2026-12-02 11:02:51

## Objects

### gui.Scaleform.daapi.view.meta.EULAMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/EULAMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "EULAMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setEULATextS", 
    "onApply", 
    "onLinkClick", 
    "requestEULAText"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.as_setEULATextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onApply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onLinkClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.requestEULAText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onLinkClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.requestEULAText (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.as_setEULATextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)