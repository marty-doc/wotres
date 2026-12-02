# gui.Scaleform.daapi.view.meta.BaseRallyViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.BaseRallyViewMeta
- **Objects:** 5
- **Updated:** 2026-12-02 11:02:43

## Objects

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractRallyView", 
    "BaseRallyViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setCoolDownS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta.as_setCoolDownS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, requestId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView - **INHERITS** -> gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta.as_setCoolDownS (Runtime class dictionary)