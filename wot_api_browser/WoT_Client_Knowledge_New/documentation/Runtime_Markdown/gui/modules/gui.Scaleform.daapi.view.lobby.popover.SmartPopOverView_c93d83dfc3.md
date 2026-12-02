# gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView
- **Objects:** 4
- **Updated:** 2026-12-02 11:01:41

## Objects

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/popover/SmartPopOverView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "SmartPopOverView", 
    "SmartPopOverViewMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta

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

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta.as_setPositionKeyPointS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valX, valY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta.as_setPositionKeyPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)