# gui.Scaleform.framework.entities.abstract.AbstractPopOverView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.abstract.AbstractPopOverView
- **Objects:** 9
- **Updated:** 2026-12-02 11:03:23

## Objects

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/abstract/AbstractPopOverView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AbstractPopOverView", 
    "HidePopoverEvent", 
    "PopOverViewMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView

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

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView"
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._handlerHidePopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView"
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView"
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.HidePopoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE_POPOVER", 
    "POPOVER_DESTROYED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta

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

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowDirectionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta"
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowPositionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta"
}

## Relationships

- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.HidePopoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowPositionS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowDirectionS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._handlerHidePopover (Runtime class dictionary)