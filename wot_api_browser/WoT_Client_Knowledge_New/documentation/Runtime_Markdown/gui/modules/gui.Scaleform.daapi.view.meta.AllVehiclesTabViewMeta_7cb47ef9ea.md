# gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:02:41

## Objects

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/AllVehiclesTabViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AllVehiclesTabViewMeta", 
    "VehicleView"
  ]
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "navigateToStore", 
    "sellItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView"
  ]
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta"
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta"
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView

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

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView"
}

### gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView"
}

## Relationships

- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.VehicleView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta.navigateToStore (Runtime class dictionary)