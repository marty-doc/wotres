# gui.prb_control.entities.base.unit.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.vehicles_watcher
- **Objects:** 69
- **Updated:** 2026-12-02 11:15:17

## Objects

### gui.prb_control.entities.base.unit.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AssignUnitCtx", 
    "IIGRController", 
    "IItemsCache", 
    "IRentalsController", 
    "REQ_CRITERIA", 
    "UNIT_SLOT", 
    "UnitVehiclesWatcher", 
    "dependency", 
    "g_clientUpdateManager", 
    "getAccountDatabaseID"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AssignUnitCtx__pID", 
    "_AssignUnitCtx__slotIdx", 
    "getPlayerID", 
    "getRequestType", 
    "getSlotIdx", 
    "isRemove"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.isRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UNIT_SLOT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_UnitVehiclesWatcher__onIgrRoomChanged", 
    "_UnitVehiclesWatcher__onRentUpdated", 
    "_UnitVehiclesWatcher__onVehiclesUpdated", 
    "fini", 
    "igrCtrl", 
    "init", 
    "itemsCache", 
    "rentals", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomType, xpFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.prb_control.entities.base.unit.vehicles_watcher.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.prb_control.entities.base.unit.vehicles_watcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getXPFactor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getRoomType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.isRemove (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.BOOSTER (Runtime class dictionary)