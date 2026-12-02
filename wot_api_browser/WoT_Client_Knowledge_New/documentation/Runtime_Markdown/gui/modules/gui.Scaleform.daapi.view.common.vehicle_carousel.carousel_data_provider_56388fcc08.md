# gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:57

## Objects

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "CarouselDataProvider", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IBattleRoyaleController", 
    "IRestBonusController", 
    "MARK_ON_GUN_RECORD", 
    "MENU", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RentLeftFormatter", 
    "SEASON_NAME_BY_TYPE", 
    "SortableDAAPIDataProvider", 
    "TOOLTIPS_CONSTANTS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "Vehicle", 
    "_getVehicleDataVO", 
    "_isLockedBackground", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "g_currentVehicle", 
    "getBattlesLeft", 
    "getButtonsAssetPath", 
    "getIconPath", 
    "getSmallIconPath", 
    "getStatusCountStyle", 
    "getStatusStrings", 
    "getVehicleDataVO", 
    "getVehicleStateAddIcon", 
    "getVehicleStateIcon", 
    "icons", 
    "isMarkOfMasteryAchieved", 
    "makeHtmlString", 
    "ms", 
    "round_py2_style_int", 
    "sortedIndices", 
    "text_styles", 
    "typing", 
    "viewkeys", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._CarouselDataProvider__resetSortedIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._addCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._addVehicleItemsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._buildVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._filterByIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getCachedSortedIndices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getCurrentVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getFilteredVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getFrontAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getSortedIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._syncRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._updateVehicleItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.findVehicleFilteredIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.getRentPromotionVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.hasBattleRoyaleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.setShowStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVehicleStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getActualXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getDailyResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getRestBonusExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getXpFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.hasActiveBattleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.isRestBonusQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.restBonusQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.getSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.getVehicleDataVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.getVehicleStateAddIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._filterByIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.hasBattleRoyaleVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._syncRandomStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getCurrentVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getFilteredVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._CarouselDataProvider__resetSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._updateVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.findVehicleFilteredIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getCachedSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.setShowStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.getRentPromotionVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._addVehicleItemsByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider._getSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter.getRentWinsLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter.getRentRankedSeasonLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter.getRentLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter.getRentTimeLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter.getUntilTimeLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter.getRentSeasonLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.RentLeftFormatter.getRentBattlesLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)