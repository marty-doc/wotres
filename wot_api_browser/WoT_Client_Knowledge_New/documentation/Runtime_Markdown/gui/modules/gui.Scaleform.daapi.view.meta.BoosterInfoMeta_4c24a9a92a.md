# gui.Scaleform.daapi.view.meta.BoosterInfoMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.BoosterInfoMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:45

## Objects

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/BoosterInfoMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "BoosterInfoMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setBoosterInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.as_setBoosterInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.as_setBoosterInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.onCancelClick (Runtime class dictionary)