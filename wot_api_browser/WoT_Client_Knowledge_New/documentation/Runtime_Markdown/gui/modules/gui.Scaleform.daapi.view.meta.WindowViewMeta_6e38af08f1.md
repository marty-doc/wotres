# gui.Scaleform.daapi.view.meta.WindowViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.WindowViewMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:03:20

## Objects

### gui.Scaleform.daapi.view.meta.WindowViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "WindowViewMeta", 
    "WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta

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

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_getGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_setGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onSourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_hideWaitingS", 
    "as_showWaitingS", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_hideWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_showWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_getGeometryS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_setGeometryS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_showWaitingS (Runtime class dictionary)