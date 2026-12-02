# gui.Scaleform.daapi.view.lobby.storage.category_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.category_view
- **Objects:** 122
- **Updated:** 2026-12-02 11:01:58

## Objects

### gui.Scaleform.daapi.view.lobby.storage.category_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseCategoryView", 
    "BaseStorageCategoryViewMeta", 
    "DAAPIDataProvider", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IStorageNovelty", 
    "InventoryCategoryView", 
    "NOVELTY_OBJECTS", 
    "REQ_CRITERIA", 
    "StorageDataProvider", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "storage_helpers", 
    "text_styles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseCategoryView__playSound", 
    "_createDataProvider", 
    "_dispose", 
    "_formatCountString", 
    "_formatTotalCountString", 
    "_goodiesCache", 
    "_itemsCache", 
    "_makeFilterWarningVO", 
    "_makeFilterWarningVOWithIcon", 
    "_populate", 
    "_update", 
    "playInfoSound", 
    "scrolledToBottom", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseStorageCategoryViewMeta.BaseStorageCategoryViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._BaseCategoryView__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatCountString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentItemsCount, totalItemsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatTotalCountString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalItemsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, btnLabel, btnTooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVOWithIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, iconSource, btnLabel, btnTooltip, smallIcon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.playInfoSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.scrolledToBottom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_getCardsDPS", 
    "as_scrollToItemS", 
    "as_showDummyScreenS", 
    "as_showFilterWarningS", 
    "playInfoSound", 
    "scrolledToBottom", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_getCardsDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_scrollToItemS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showDummyScreenS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showFilterWarningS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.playInfoSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.scrolledToBottom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_dispose", 
    "buildList", 
    "clearItemWrapper", 
    "collection", 
    "emptyItem", 
    "lengthHandler", 
    "pyLength", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "refresh", 
    "requestItemAtHandler", 
    "requestItemRangeHandler", 
    "setItemWrapper"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.clearItemWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.lengthHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemAtHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemRangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.setItemWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IStorageNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getInvVehicleCriteria", 
    "_getItemList", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getItemTypeIDs", 
    "_getRequestCriteria", 
    "_getVO", 
    "_getVoList", 
    "_inventoryUpdatesCallback", 
    "_populate", 
    "_update", 
    "containItemType", 
    "scrolledToBottom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getInvVehicleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._inventoryUpdatesCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.containItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.scrolledToBottom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "buildList", 
    "collection", 
    "emptyItem", 
    "fini"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsVoList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.storage.category_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.category_view - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IStorageNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_getCardsDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showFilterWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_scrollToItemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.playInfoSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showDummyScreenS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.containItemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getInvVehicleCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._inventoryUpdatesCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.category_view - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemRangeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.lengthHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.clearItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.setItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseStorageCategoryViewMeta.BaseStorageCategoryViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._BaseCategoryView__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatCountString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVOWithIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.playInfoSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatTotalCountString (Runtime class dictionary)