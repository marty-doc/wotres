# gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:03:13

## Objects

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/StorageVehicleSelectPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "StorageVehicleSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.SmartPopOverView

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

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "applyFilters", 
    "as_getTableDPS", 
    "as_setInitDataS", 
    "as_showDummyS", 
    "as_updateSearchS", 
    "as_updateTableSortFieldS", 
    "changeSearchNameVehicle", 
    "setVehicleSelected"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.applyFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, level, isMain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_getTableDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_showDummyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateSearchS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, searchInputLabel, searchInputName, searchInputTooltip, searchInputMaxChars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateTableSortFieldS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sortField, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.changeSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.setVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, autoClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_getTableDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateTableSortFieldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_updateSearchS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_showDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.StorageVehicleSelectPopoverMeta.StorageVehicleSelectPopoverMeta.applyFilters (Runtime class dictionary)