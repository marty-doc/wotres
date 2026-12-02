# gui.impl.lobby.hangar.base.vehicles_filter_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.base.vehicles_filter_component
- **Objects:** 25
- **Updated:** 2026-12-02 11:12:06

## Objects

### gui.impl.lobby.hangar.base.vehicles_filter_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IVehicleFilter", 
    "VehiclesFilterComponent", 
    "_VEHICLE_UPDATES", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewkeys"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.base.vehicles_filter_component.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicles_filter_component.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.vehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.vehicles_filter_component.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.vehicles_filter_component - **IMPORTS** -> Event (Runtime module namespace reference)