# gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta
- **Objects:** 12
- **Updated:** 2026-12-02 11:03:19

## Objects

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "VehicleSelectorPopupMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setFiltersDataS", 
    "as_setListDataS", 
    "as_setListModeS", 
    "as_setListRendererS", 
    "as_setTextsS", 
    "onFiltersUpdate", 
    "onSelectVehicles"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setFiltersDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listData, selectedItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMultipleSelect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListRendererS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listRenderer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

**Additional Topics:** Graphics and Rendering

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setTextsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, titleText, infoText, selectButtonLabel, cancelButtonLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onFiltersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, isMain, level, compatibleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onSelectVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onSelectVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setFiltersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.onFiltersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setTextsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.VehicleSelectorPopupMeta.as_setListRendererS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleSelectorPopupMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)