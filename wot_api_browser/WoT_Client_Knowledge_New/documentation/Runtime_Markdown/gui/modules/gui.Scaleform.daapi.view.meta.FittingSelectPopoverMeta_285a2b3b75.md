# gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta
- **Objects:** 12
- **Updated:** 2026-12-02 11:02:53

## Objects

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FittingSelectPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "as_updateS", 
    "buyVehicleModule", 
    "listOverlayClosed", 
    "onManageBattleAbilitiesClicked", 
    "setAutoRearm", 
    "setCurrentTab", 
    "setVehicleModule", 
    "showModuleInfo", 
    "upgradeVehicleModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.buyVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.listOverlayClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.setAutoRearm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, autoRearm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.setVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.showModuleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.upgradeVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.buyVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.listOverlayClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.upgradeVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta.setAutoRearm (Runtime class dictionary)