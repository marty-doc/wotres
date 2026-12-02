# gui.Scaleform.daapi.view.meta.PopOverViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.PopOverViewMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:03:02

## Objects

### gui.Scaleform.daapi.view.meta.PopOverViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/PopOverViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PopOverViewMeta", 
    "WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setArrowDirectionS", 
    "as_setArrowPositionS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowDirectionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowPositionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta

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

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_hideWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_showWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowDirectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_showWaitingS (Runtime class dictionary)