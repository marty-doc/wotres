# gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:03:19

## Objects

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "VehicleSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.SmartPopOverView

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

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addButtonClicked", 
    "applyFilters", 
    "as_getTableDPS", 
    "as_setAddButtonStateS", 
    "as_setInitDataS", 
    "as_updateTableSortFieldS", 
    "setVehicleSelected"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.addButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.applyFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, level, isMain, hangarOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_getTableDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setAddButtonStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_updateTableSortFieldS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sortField, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.setVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, autoClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_getTableDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_updateTableSortFieldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setAddButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta.addButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)