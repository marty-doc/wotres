# gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:02:56

## Objects

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/LegalInfoWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "LegalInfoWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setLegalInfoS", 
    "getLegalInfo", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.as_setLegalInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, legalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.getLegalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.getLegalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.as_setLegalInfoS (Runtime class dictionary)