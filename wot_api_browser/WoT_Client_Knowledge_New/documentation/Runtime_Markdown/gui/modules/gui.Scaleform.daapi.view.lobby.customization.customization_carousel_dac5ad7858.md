# gui.Scaleform.daapi.view.lobby.customization.customization_carousel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.customization_carousel
- **Objects:** 331
- **Updated:** 2026-12-02 11:01:11

## Objects

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_carousel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "AttributeCarouselFilter", 
    "C11N_ITEM_TYPE_MAP", 
    "CarouselCache", 
    "CarouselData", 
    "CustomizationArrowVO", 
    "CustomizationBookmarkVO", 
    "CustomizationCarouselDataProvider", 
    "CustomizationFilterLogger", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "DisjunctionCarouselFilter", 
    "EMPTY_ITEM_ID", 
    "FilterAliases", 
    "FilterAttributes", 
    "FilterTypes", 
    "FormfactorsCarouselFilter", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "ItemTags", 
    "ItemsData", 
    "OrderedDict", 
    "ProjectionDecalFormTags", 
    "R", 
    "REQ_CRITERIA", 
    "Rarity", 
    "RequestCriteria", 
    "SeasonType", 
    "SelectedItem", 
    "SimpleCarouselFilter", 
    "SortableDAAPIDataProvider", 
    "TYPES_ORDER", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "cached_property", 
    "chain", 
    "comparisonKey", 
    "defaultdict", 
    "dependency", 
    "g_currentVehicle", 
    "getAncestors", 
    "getBaseStyleItems", 
    "getGroupHelper", 
    "getInheritors", 
    "isItemLimitReached", 
    "isItemUsedUp", 
    "isStatTrackerTabEnabled", 
    "iteritems", 
    "lfilter", 
    "logging", 
    "namedtuple", 
    "reduce", 
    "typing", 
    "vehicleHasSlot", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "attribute", 
    "clear", 
    "fini", 
    "update", 
    "values"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.attribute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.values

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_CarouselCache__eventsCache", 
    "_CarouselCache__getCarouselData", 
    "_CarouselCache__initCache", 
    "_CarouselCache__initEditableStyleItemsData", 
    "_CarouselCache__initItemsData", 
    "_CarouselCache__invalidateEditableStyleCache", 
    "_CarouselCache__itemsCache", 
    "_CarouselCache__service", 
    "fini", 
    "getCarouselData", 
    "getEnabledTabs", 
    "getItemsData", 
    "getVisibleTabs", 
    "invalidateCarouselData", 
    "invalidateItemsData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__getCarouselData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__initCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__initEditableStyleItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__initItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__invalidateEditableStyleCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getCarouselData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getEnabledTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getItemsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getVisibleTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.invalidateCarouselData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.invalidateItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "arrows", 
    "bookmarks", 
    "items", 
    "showSeparators", 
    "sizes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationArrowVO(index, enabled)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "index"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationArrowVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationArrowVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO.index

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationBookmarkVO(bookmarkName, bookmarkIndex)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bookmarkIndex", 
    "bookmarkName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationBookmarkVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationBookmarkVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO.bookmarkIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO.bookmarkName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_CustomizationCarouselDataProvider__createFilterCriteria", 
    "_CustomizationCarouselDataProvider__createSortCriteria", 
    "_CustomizationCarouselDataProvider__getSelectedGroupIdx", 
    "_CustomizationCarouselDataProvider__initFilters", 
    "_CustomizationCarouselDataProvider__service", 
    "_CustomizationCarouselDataProvider__setSelectedGroupIdx", 
    "_CustomizationCarouselDataProvider__updateCarouselData", 
    "_CustomizationCarouselDataProvider__updateSelection", 
    "_CustomizationCarouselDataProvider__updateSwitchers", 
    "_dispose", 
    "buildList", 
    "clearFilter", 
    "collection", 
    "emptyItem", 
    "getAppliedItems", 
    "getArrowsData", 
    "getBaseStyleItems", 
    "getBookmarskData", 
    "getCarouselData", 
    "getDependentItems", 
    "getEnabledTabs", 
    "getFilterData", 
    "getItemIndexHandler", 
    "getItemSizeData", 
    "getItemsData", 
    "getNextItem", 
    "getShowSeparatorsData", 
    "getVisibleTabs", 
    "hasAppliedFilter", 
    "invalidateFilteredItems", 
    "invalidateItems", 
    "isFilterApplied", 
    "itemCount", 
    "onModeChanged", 
    "processDependentParams", 
    "pyGetSelectedIdx", 
    "refresh", 
    "selectItem", 
    "sortedCollection", 
    "totalItemCount", 
    "updateCarouselFilter", 
    "updateSelectedGroup"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__getSelectedGroupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__initFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__setSelectedGroupIdx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateCarouselData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSwitchers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.clearFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getArrowsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getBaseStyleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getBookmarskData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getCarouselData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getDependentItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getEnabledTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getFilterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getItemIndexHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getItemSizeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getItemsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getNextItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reverse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getShowSeparatorsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getVisibleTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.hasAppliedFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.invalidateFilteredItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.invalidateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.isFilterApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterType, *alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.itemCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.onModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeId, prevModeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.processDependentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.totalItemCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.updateCarouselFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterType, value, *alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.updateSelectedGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_CustomizationFilterLogger__ctx", 
    "_CustomizationFilterLogger__needToLogFilterClick", 
    "_CustomizationFilterLogger__service", 
    "onFilterClick", 
    "onGroupFilterClick", 
    "onPrimaryFilterClick", 
    "onRarityFilterClick", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onGroupFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onPrimaryFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onRarityFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationModes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationViewKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ATTACHMENTS_VIDEO", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_HANGAR_3D_SCENE", 
    "CUSTOMIZATION_RARITY_REWARD_VIEW", 
    "EXTERIOR", 
    "HANGAR", 
    "VEHICLES_LIST", 
    "VEHICLE_CAROUSEL", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationViewKeys"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "criteria", 
    "fini", 
    "isApplied", 
    "isAvailable", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.isApplied

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.isEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FilterAliases

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EDITABLE_STYLES", 
    "FANTASTICAL", 
    "HISTORIC", 
    "LOCKED", 
    "NON_EDITABLE_STYLES", 
    "NON_HISTORIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FilterAttributes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "RARITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FilterTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "APPLIED", 
    "EDITABLE_STYLES", 
    "FORMFACTORS", 
    "HISTORIC", 
    "INVENTORY", 
    "PROGRESSION", 
    "RARITY", 
    "USED_UP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "fini", 
    "formfactors", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.formfactors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.GUI_ITEM_TYPE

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ItemTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ItemsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "hasProgressiveItems", 
    "hasQuestProgressItems", 
    "hasUsedUpItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ProjectionDecalFormTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.R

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

**Additional Topics:** Hangar and Garage, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SeasonType"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectedItem(intCD, idx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "idx", 
    "intCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectedItem object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectedItem object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem.idx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "criteria", 
    "fini", 
    "isApplied", 
    "isAvailable", 
    "isEnabled", 
    "isInverse", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isInverse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.comparisonKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_carousel.defaultdict"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.g_currentVehicle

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.getAncestors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD, styleDependencies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.getBaseStyleItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.getGroupHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.getInheritors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD, styleDependencies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.isItemLimitReached

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.isItemUsedUp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.isStatTrackerTabEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.vehicleHasSlot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.customization_carousel.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.customization_carousel - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain.from_iterable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.chain.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.formfactors (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FormfactorsCarouselFilter.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem.idx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem.intCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SelectedItem._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ItemsData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__getCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__initEditableStyleItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__invalidateEditableStyleCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.invalidateItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.invalidateCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__initCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getVisibleTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache._CarouselCache__initItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getEnabledTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselCache.getCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.RequestCriteria.conditions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO.bookmarkIndex (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO.bookmarkName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationBookmarkVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO.index (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationArrowVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onGroupFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onRarityFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onPrimaryFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FilterAliases - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationViewKeys - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationViewKeys._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CarouselData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.values (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.attribute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.AttributeCarouselFilter.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.isApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.criteria (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.isAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.DisjunctionCarouselFilter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.onModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__getSelectedGroupIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.hasAppliedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.itemCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createSortCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.updateSelectedGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.updateCarouselFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getNextItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.processDependentParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.invalidateFilteredItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.clearFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getVisibleTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getBaseStyleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.isFilterApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.invalidateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getBookmarskData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSwitchers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getArrowsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getItemIndexHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getEnabledTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__setSelectedGroupIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getShowSeparatorsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getDependentItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__initFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createFilterCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.totalItemCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getItemSizeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.CustomizationCarouselDataProvider.getCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FilterAttributes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.FilterTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isInverse (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.criteria (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_carousel.SimpleCarouselFilter.isEnabled (Runtime class dictionary)