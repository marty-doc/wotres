# gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta
- **Objects:** 5
- **Updated:** 2026-12-02 11:03:14

## Objects

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/TankgirlsPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "TankgirlsPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.SmartPopOverView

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

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setListDataProviderS", 
    "onRecruitClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.as_setListDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.onRecruitClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.onRecruitClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.as_setListDataProviderS (Runtime class dictionary)