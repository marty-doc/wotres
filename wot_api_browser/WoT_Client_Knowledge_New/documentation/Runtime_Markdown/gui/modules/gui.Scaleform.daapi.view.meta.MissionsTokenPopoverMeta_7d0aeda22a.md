# gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:59

## Objects

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/MissionsTokenPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MissionsTokenPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setListDataProviderS", 
    "as_setStaticDataS", 
    "onBuyBtnClick", 
    "onQuestClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setListDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setStaticDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onBuyBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onQuestClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setStaticDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onBuyBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setListDataProviderS (Runtime class dictionary)