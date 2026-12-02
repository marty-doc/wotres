# gui.Scaleform.daapi.view.meta.ModuleInfoMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ModuleInfoMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:03:00

## Objects

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ModuleInfoMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ModuleInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setModuleInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.as_setModuleInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta"
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.as_setModuleInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.onCancelClick (Runtime class dictionary)