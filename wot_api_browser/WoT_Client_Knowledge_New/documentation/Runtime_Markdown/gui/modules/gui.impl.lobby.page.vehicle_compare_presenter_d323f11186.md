# gui.impl.lobby.page.vehicle_compare_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.vehicle_compare_presenter
- **Objects:** 87
- **Updated:** 2026-12-02 11:12:50

## Objects

### gui.impl.lobby.page.vehicle_compare_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "VehicleCompareModel", 
    "VehicleComparePresenter", 
    "VehicleModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "fillVehicleModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache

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

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket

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

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "getVehicles", 
    "getVehiclesType", 
    "setIsEnabled", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleComparePresenter__comparisonBasket", 
    "_VehicleComparePresenter__itemsCache", 
    "_VehicleComparePresenter__onCountChanged", 
    "_VehicleComparePresenter__updateIsEnabled", 
    "_VehicleComparePresenter__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__onCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "AT_SPG", 
    "CHINA", 
    "COLLECTOR_VEHICLES_TAG", 
    "CZECH", 
    "EARN_CRYSTALS", 
    "FRANCE", 
    "GERMANY", 
    "HEAVY_TANK", 
    "ITALY", 
    "JAPAN", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "POLAND", 
    "PREMIUM_IGR_TAG", 
    "PREMIUM_TAG", 
    "SPECIAL", 
    "SPG", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "WOT_PLUS_TAG", 
    "_initialize", 
    "getIsPremium", 
    "getLongName", 
    "getName", 
    "getNation", 
    "getRoleKey", 
    "getTags", 
    "getTechName", 
    "getTier", 
    "getType", 
    "getVehicleCD", 
    "setIsPremium", 
    "setLongName", 
    "setName", 
    "setNation", 
    "setRoleKey", 
    "setTags", 
    "setTechName", 
    "setTier", 
    "setType", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getLongName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getRoleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setLongName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setRoleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setRoleKey (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getNation (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setNation (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTags (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTier (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getLongName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setLongName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTier (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getVehicleCD (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setVehicleCD (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTechName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTags (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTechName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getRoleKey (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__onCountChanged (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)