# gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:03:11

## Objects

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/SmartPopOverViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractPopOverView", 
    "SmartPopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_dispose", 
    "_handlerHidePopover", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView"
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._handlerHidePopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView"
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView"
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setPositionKeyPointS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta.as_setPositionKeyPointS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valX, valY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta.as_setPositionKeyPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._handlerHidePopover (Runtime class dictionary)