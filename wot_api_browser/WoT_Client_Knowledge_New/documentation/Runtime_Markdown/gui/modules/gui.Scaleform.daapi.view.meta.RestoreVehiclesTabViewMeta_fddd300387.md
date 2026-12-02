# gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:03:08

## Objects

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/RestoreVehiclesTabViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "RestoreVehiclesTabViewMeta", 
    "VehicleView"
  ]
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "restoreItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView"
  ]
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta.restoreItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getItemTypeID", 
    "_getVO", 
    "_onCacheResync", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView"
}

## Relationships

- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.VehicleView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta.restoreItem (Runtime class dictionary)