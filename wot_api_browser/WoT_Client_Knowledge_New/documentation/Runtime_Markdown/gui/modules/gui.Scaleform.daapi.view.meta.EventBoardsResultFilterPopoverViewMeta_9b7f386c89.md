# gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta
- **Objects:** 5
- **Updated:** 2026-12-02 11:02:52

## Objects

### gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsResultFilterPopoverViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EventBoardsResultFilterPopoverViewMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "changeFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.SmartPopOverView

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

## Relationships

- gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta.changeFilter (Runtime class dictionary)