# web.client_web_api.util.vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.util.vehicle
- **Objects:** 48
- **Updated:** 2026-12-02 11:23:40

## Objects

### web.client_web_api.util.vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/util/vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "C2WHandler", 
    "CACHE_SYNC_REASON", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "VehicleCompareEventHandler", 
    "VehicleStateEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### web.client_web_api.util.vehicle.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### web.client_web_api.util.vehicle.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### web.client_web_api.util.vehicle.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### web.client_web_api.util.vehicle.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### web.client_web_api.util.vehicle.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.CACHE_SYNC_REASON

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

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleCompareEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleCompareEventHandler__comparisonBasket", 
    "_VehicleCompareEventHandler__onComparisonBasketChange", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.VehicleCompareEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleCompareEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.VehicleCompareEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleCompareEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.VehicleCompareEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleStateEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleStateEventHandler__itemsCache", 
    "_VehicleStateEventHandler__onVehicleStateChanged", 
    "_VehicleStateEventHandler__sendVehicleState", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleStateEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.VehicleStateEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.util.vehicle.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- web.client_web_api.util.vehicle.VehicleCompareEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.util.vehicle.VehicleCompareEventHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.VehicleCompareEventHandler.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleCompareEventHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.VehicleCompareEventHandler.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleCompareEventHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange (Runtime class dictionary)
- web.client_web_api.util.vehicle.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- web.client_web_api.util.vehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.client_web_api.util.vehicle.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.util.vehicle.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.util.vehicle.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.util.vehicle.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.util.vehicle.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.util.vehicle.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.VehicleStateEventHandler.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.VehicleStateEventHandler.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.client_web_api.util.vehicle.IItemsCache - **DECLARES_PROPERTY** -> web.client_web_api.util.vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- web.client_web_api.util.vehicle.IItemsCache - **DECLARES_PROPERTY** -> web.client_web_api.util.vehicle.IItemsCache.items (Runtime property descriptor)
- web.client_web_api.util.vehicle.IItemsCache - **DECLARES_PROPERTY** -> web.client_web_api.util.vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.client_web_api.util.vehicle.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IItemsCache.update (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IItemsCache.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IItemsCache.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.util.vehicle.IItemsCache.onDisconnected (Runtime class dictionary)