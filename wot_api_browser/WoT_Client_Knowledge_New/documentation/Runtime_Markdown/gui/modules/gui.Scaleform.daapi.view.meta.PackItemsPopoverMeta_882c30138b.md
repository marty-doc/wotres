# gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta
- **Objects:** 5
- **Updated:** 2026-12-02 11:03:00

## Objects

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/PackItemsPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PackItemsPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setItemsS", 
    "showTooltip"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.as_setItemsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.showTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.as_setItemsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.showTooltip (Runtime class dictionary)