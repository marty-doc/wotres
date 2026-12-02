# gui.Scaleform.framework.entities.abstract.AbstractWindowView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.abstract.AbstractWindowView
- **Objects:** 10
- **Updated:** 2026-12-02 11:03:24

## Objects

### gui.Scaleform.framework.entities.abstract.AbstractWindowView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AbstractWindowView", 
    "WindowViewMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView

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

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_getGeometryS", 
    "as_setGeometryS", 
    "onSourceLoaded", 
    "onTryClosing", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.as_getGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta"
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.as_setGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta"
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.onSourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta"
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta"
}

### gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta"
}

## Relationships

- gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.as_getGeometryS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.onTryClosing (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.WindowViewMeta.as_setGeometryS (Runtime class dictionary)