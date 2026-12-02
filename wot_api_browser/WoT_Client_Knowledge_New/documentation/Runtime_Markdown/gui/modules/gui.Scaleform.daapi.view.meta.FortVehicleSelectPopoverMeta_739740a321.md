# gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:02:54

## Objects

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/FortVehicleSelectPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FortVehicleSelectPopoverMeta", 
    "VehicleSelectPopoverBase"
  ]
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onFilterChange", 
    "onFrozenChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase"
  ]
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFilterChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFrozenChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_dispose", 
    "_initDP", 
    "_updateSortField", 
    "onWindowClose", 
    "setVehicleSelected"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._initDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._updateSortField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

### gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.setVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, autoClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase"
}

## Relationships

- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleSelectPopoverMeta.VehicleSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._initDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._updateSortField (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.VehicleSelectPopoverBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta.onFrozenChange (Runtime class dictionary)