# gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:57

## Objects

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CarouselDataProvider", 
    "CarouselEnvironment", 
    "CarouselEnvironmentMeta", 
    "CarouselFilter", 
    "Configs", 
    "FilterSetupContext", 
    "GUI_ITEM_TYPE", 
    "IBattleSessionProvider", 
    "ICarouselEnvironment", 
    "IClanLockController", 
    "IEpicBattleMetaGameController", 
    "IGlobalListener", 
    "IIGRController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "IRentalsController", 
    "IS_KOREA", 
    "ISettingsCore", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "dependency", 
    "formatCountString", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "getButtonsAssetPath", 
    "i18n", 
    "makeTooltip", 
    "renewableSubscriptionsConfigSchema", 
    "settings_constants", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CACHE_SYNC_REASON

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_CarouselDataProvider__resetSortedIndices", 
    "_CarouselDataProvider__updateCurrentVehicle", 
    "_addCriteria", 
    "_addVehicleItemsByCriteria", 
    "_battleRoyaleController", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_dispose", 
    "_filterByIndices", 
    "_getAdditionalItemsIndexes", 
    "_getCachedSortedIndices", 
    "_getCurrentVehicles", 
    "_getFilteredVehicles", 
    "_getFrontAdditionalItemsIndexes", 
    "_getSortedIndices", 
    "_getVehicleStats", 
    "_populate", 
    "_setBaseCriteria", 
    "_syncRandomStats", 
    "_updateVehicleItems", 
    "_vehicleComparisonKey", 
    "applyFilter", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "filter", 
    "findVehicleFilteredIndex", 
    "fini", 
    "getCurrentVehiclesCount", 
    "getRentPromotionVehiclesCount", 
    "getTotalVehiclesCount", 
    "hasBattleRoyaleVehicles", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "pyGetSelectedIdx", 
    "selectVehicle", 
    "setShowStats", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__resetSortedIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addVehicleItemsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._filterByIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCachedSortedIndices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCurrentVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFilteredVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFrontAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getSortedIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._syncRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._updateVehicleItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.findVehicleFilteredIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getRentPromotionVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasBattleRoyaleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.setShowStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVehicleStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_CAROUSEL_FILTERS", 
    "_CarouselEnvironment__battleSession", 
    "_CarouselEnvironment__onCacheResync", 
    "_CarouselEnvironment__onCurrentVehicleChanged", 
    "_CarouselEnvironment__onVehicleBecomeElite", 
    "_CarouselEnvironment__onVehicleClientStateChanged", 
    "_CarouselEnvironment__updateClanLocks", 
    "_CarouselEnvironment__updateEpicSeasonRent", 
    "_CarouselEnvironment__updateIgrType", 
    "_CarouselEnvironment__updateRankedBonusBattles", 
    "_CarouselEnvironment__updateRent", 
    "_DISABLED_FILTERS", 
    "_callPopoverCallback", 
    "_dispose", 
    "_getFilters", 
    "_initDataProvider", 
    "_makeFilterVO", 
    "_onCarouselSettingsChange", 
    "_onConfigModelUpdated", 
    "_onServerSettingChanged", 
    "_populate", 
    "applyFilter", 
    "blinkCounter", 
    "clanLock", 
    "epicController", 
    "filter", 
    "formatCountVehicles", 
    "getCurrentVehiclesCount", 
    "getTotalVehiclesCount", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "igrCtrl", 
    "itemsCache", 
    "lobbyContext", 
    "onDequeued", 
    "onEnqueued", 
    "onPlayerStateChanged", 
    "onPrbEntitySwitched", 
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitPlayerStateChanged", 
    "rankedController", 
    "rentals", 
    "resetFilters", 
    "selectVehicle", 
    "setPopoverCallback", 
    "settingsCore", 
    "updateAvailability", 
    "updateHotFilters", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, isFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomType, xpFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._callPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._initDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._makeFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterID, contexts, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.formatCountVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.setPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "as_blinkCounterS", 
    "as_getDataProviderS", 
    "as_hideCounterS", 
    "as_initCarouselFilterS", 
    "as_setCarouselFilterS", 
    "as_setEnabledS", 
    "as_setInitDataS", 
    "as_showCounterS", 
    "resetFilters", 
    "selectVehicle", 
    "updateHotFilters"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_blinkCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_getDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_hideCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_initCarouselFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setCarouselFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_showCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, countText, isAttention)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.updateHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CarouselFilter__getCurrentVehicleClasses", 
    "_CarouselFilter__resetRoles", 
    "_getFromServerStorage", 
    "_saveToServer", 
    "_setCriteriaGroups", 
    "load", 
    "save", 
    "settingsCore", 
    "switch"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__resetRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._getFromServerStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._saveToServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._setCriteriaGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.FilterSetupContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "applyFilter", 
    "blinkCounter", 
    "filter", 
    "formatCountVehicles", 
    "getCustomParams", 
    "hasCustomization", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "hasRoles", 
    "setPopoverCallback", 
    "setRowCount", 
    "updateHotFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.formatCountVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.getCustomParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setPopoverCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.updateHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IClanLockController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onClanLockUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IS_KOREA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.formatCountString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentVehiclesCount, totalVehiclesCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.getButtonsAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.FilterSetupContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.getCustomParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IClanLockController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_initCarouselFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_blinkCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_getDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_showCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setCarouselFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_hideCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **INHERITS** -> gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._saveToServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getRoomType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._filterByIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasBattleRoyaleVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._syncRandomStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCurrentVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFilteredVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__resetSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._updateVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.findVehicleFilteredIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCachedSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.setShowStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getRentPromotionVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addVehicleItemsByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)