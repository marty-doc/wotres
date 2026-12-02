# gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:02:59

## Objects

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/MissionsFilterPopoverViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MissionsFilterPopoverViewMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_enableDefaultBtnS", 
    "as_setInitDataS", 
    "as_setStateS", 
    "changeFilter", 
    "setDefaultFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_enableDefaultBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hideUnavailable, hideDone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.setDefaultFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_enableDefaultBtnS (Runtime class dictionary)