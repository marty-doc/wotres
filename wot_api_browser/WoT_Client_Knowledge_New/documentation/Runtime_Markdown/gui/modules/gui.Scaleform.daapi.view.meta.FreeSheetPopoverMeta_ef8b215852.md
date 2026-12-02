# gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta
- **Objects:** 6
- **Updated:** 2026-12-02 11:02:54

## Objects

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/FreeSheetPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FreeSheetPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "as_setListDataProviderS", 
    "onTaskClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setListDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.onTaskClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.onTaskClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setListDataProviderS (Runtime class dictionary)