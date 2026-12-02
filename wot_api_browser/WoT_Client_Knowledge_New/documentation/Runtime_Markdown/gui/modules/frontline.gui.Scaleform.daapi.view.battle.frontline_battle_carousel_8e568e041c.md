# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel
- **Objects:** 350
- **Updated:** 2026-12-02 10:59:01

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "BattleCarouselDataProvider", 
    "BattleCarouselFilter", 
    "BattleTankCarousel", 
    "BattleTankCarouselMeta", 
    "BigWorld", 
    "CarouselDataProvider", 
    "CarouselFilter", 
    "DEFAULT_VEHICLE_PLAY_LIST", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_CLIENT_2", 
    "Event", 
    "FILTER_KEYS", 
    "FLRentedCriteriaGroup", 
    "FL_RENT", 
    "FRONTLINE_BATTLE_VIEW_ALIASES", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "IGuiItemsFactory", 
    "IVehiclePlaylistsController", 
    "ItemsCollection", 
    "R", 
    "RES_ICONS", 
    "VEHICLE_LEVELS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "VehicleData", 
    "_CAROUSEL_FILTERS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getButtonsAssetPath", 
    "getEpicVehicleDataVO", 
    "getFilterSetupContexts", 
    "listvalues", 
    "logging", 
    "nations", 
    "respawn_utils", 
    "weakref"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_BattleCarouselDataProvider__buildSeparatorItems", 
    "_BattleCarouselDataProvider__calculateCountOfVehicleLevels", 
    "_BattleCarouselDataProvider__getVehLevelsUnlockInBattle", 
    "_BattleCarouselDataProvider__isVehicleLevelsFilterNeeded", 
    "_BattleCarouselDataProvider__vehPlaylistsCtrl", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_getVehicleStats", 
    "_syncRandomStats", 
    "_vehicleComparisonKey", 
    "applyFilter", 
    "clear", 
    "collection", 
    "getAvailableLevels", 
    "getCurrentVehiclesCount", 
    "getIndexToScroll", 
    "getSelectedVehicle", 
    "getVehiclePlayList", 
    "getVisibleVehiclesIntCDs", 
    "hasRentedVehicles", 
    "selectVehicle", 
    "selectVehicleByID", 
    "sessionProvider", 
    "setShowStats", 
    "updateVehicleStates"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__buildSeparatorItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__calculateCountOfVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__getVehLevelsUnlockInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__isVehicleLevelsFilterNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._syncRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getAvailableLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getIndexToScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVehiclePlayList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVisibleVehiclesIntCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevelsToScroll)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicleByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.setShowStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVehicleStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.updateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsStatesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleCarouselFilter__epicController", 
    "_BattleCarouselFilter__vehiclePlaylistsCtrl", 
    "_setCriteriaGroups"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter._setCriteriaGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_BattleTankCarousel__onViewLoaded", 
    "_BattleTankCarousel__vehiclePlaylistsCtrl", 
    "_DISABLED_FILTERS", 
    "_dispose", 
    "_getFilters", 
    "_getFiltersVisible", 
    "_getInitialFilterVO", 
    "_initDataProvider", 
    "_makeFilterVO", 
    "_populate", 
    "getCustomParams", 
    "getSelectedVehicle", 
    "getVehiclePlayList", 
    "hasRentedVehicles", 
    "latePopulate", 
    "resetPlaylistAndFilters", 
    "selectVehicleByID", 
    "sessionProvider", 
    "setFilter", 
    "show", 
    "sortVehicles", 
    "updateVehicleStates"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._BattleTankCarousel__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFiltersVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getInitialFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contexts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._initDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._makeFilterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterID, contexts, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getCustomParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getVehiclePlayList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.latePopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.resetPlaylistAndFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.selectVehicleByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.sortVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.updateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsStatesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_scrollToSlotS", 
    "as_useExtendedCarouselS", 
    "resetPlaylistAndFilters", 
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_scrollToSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_useExtendedCarouselS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.resetPlaylistAndFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._filterByIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__resetRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._getFromServerStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._saveToServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._setCriteriaGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.DEFAULT_VEHICLE_PLAY_LIST

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.EPICBATTLE_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EPICBATTLE_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.EPICBATTLE_CAROUSEL_FILTER_CLIENT_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EPICBATTLE_CAROUSEL_FILTER_CLIENT_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FILTER_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FRONTLINE_BATTLE_VIEW_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "FRONTLINE_BATTLE_TANK_CAROUSEL", 
    "FRONTLINE_CAROUSEL_FILTER_POPOVER", 
    "FRONTLINE_DEPLOYMENT_MAP", 
    "FRONTLINE_INGAME_RANK", 
    "FRONTLINE_MISSIONS_PANEL", 
    "FRONTLINE_MODIFICATION_PANEL", 
    "FRONTLINE_OVERVIEW_MAP_SCREEN", 
    "FRONTLINE_PLATOON_PANEL", 
    "FRONTLINE_RECOVERY_PANEL", 
    "FRONTLINE_REINFORCEMENT_PANEL", 
    "FRONTLINE_RESPAWN_AMMUNITION_PANEL", 
    "FRONTLINE_RESPAWN_VIEW", 
    "FRONTLINE_SCORE_PANEL", 
    "FRONTLINE_UPGRADE_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

**Additional Topics:** Hangar and Garage

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.clearModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.createPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.deletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.discardModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.generateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getPlaylistDataByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.initPlayLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.iterPlaylists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.saveModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.simplePlayListParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pStrData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.updateModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleData__updateRespawnVehicles", 
    "dispose", 
    "getRawVehicleData", 
    "getVehicles", 
    "isSynced", 
    "itemsFactory", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData._VehicleData__updateRespawnVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getRawVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.getButtonsAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.getEpicVehicleDataVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.getFilterSetupContexts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FILTER_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection.filter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> nations (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FRONTLINE_BATTLE_VIEW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData._VehicleData__updateRespawnVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getRawVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.isSynced (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup - **INHERITS** -> gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.isApplicableFor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankman (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createBadge (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createShell (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.applyFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicleByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__isVehicleLevelsFilterNeeded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.setShowStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getAvailableLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__buildSeparatorItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getIndexToScroll (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.updateVehicleStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getSelectedVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._syncRandomStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVisibleVehiclesIntCDs (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__getVehLevelsUnlockInBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.collection (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__calculateCountOfVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVehiclePlayList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **INHERITS** -> gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.load (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.switch (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._saveToServer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.save (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> logging (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_useExtendedCarouselS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.resetPlaylistAndFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_scrollToSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.setFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.latePopulate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.show (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.resetPlaylistAndFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.selectVehicleByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFiltersVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._initDataProvider (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.setFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.updateVehicleStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getSelectedVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.sortVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getCustomParams (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._makeFilterVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getInitialFilterVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getVehiclePlayList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._BattleTankCarousel__onViewLoaded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> weakref (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getResource (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterNation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMapPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLevelIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.respawn.respawn_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter._setCriteriaGroups (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasEventVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.applyFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.updateVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getVehicleStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._filterByIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasBattleRoyaleVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._syncRandomStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.buildList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getCurrentVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getFilteredVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._CarouselDataProvider__resetSortedIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._updateVehicleItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.filter (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.findVehicleFilteredIndex (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.selectVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.collection (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getCachedSortedIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.setShowStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._buildVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getRentPromotionVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getTotalVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._addVehicleItemsByCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._addCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.emptyItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getSortedIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel - **IMPORTS** -> Event (Runtime module namespace reference)