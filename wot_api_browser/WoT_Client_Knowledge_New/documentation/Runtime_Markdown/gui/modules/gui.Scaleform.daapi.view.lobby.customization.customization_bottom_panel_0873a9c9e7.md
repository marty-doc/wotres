# gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:11

## Objects

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_bottom_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "AccountSettings", 
    "Area", 
    "BigWorld", 
    "BillPopoverButtons", 
    "C11nId", 
    "CUSTOMIZATION_SECTION", 
    "CUSTOMIZATION_STYLE_ITEMS_VISITED", 
    "CUSTOMIZATION_TABS_VISITED", 
    "CustomizationBottomPanel", 
    "CustomizationBottomPanelLogger", 
    "CustomizationBottomPanelMeta", 
    "CustomizationButtons", 
    "CustomizationCarouselDataProvider", 
    "CustomizationCarouselDataVO", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "FilterAliases", 
    "FilterTypes", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "ISettingsCore", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_TYPES", 
    "Money", 
    "OnceOnlyHints", 
    "PROJECTION_DECAL_HINT_SHOWN_FIELD", 
    "ProjectionDecalComponent", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "VEHICLE_CUSTOMIZATION", 
    "VIEW_ALIAS", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "buildCustomizationItemDataVO", 
    "checkSlotsFilling", 
    "comparisonKey", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "getItemPricesVO", 
    "getMoneyVO", 
    "getMultiSlot", 
    "getTotalPurchaseInfo", 
    "icons", 
    "isItemUsedUp", 
    "makeTooltip", 
    "namedtuple", 
    "partial", 
    "showBrowserOverlayView", 
    "showVehiclesSidebarDialogWindow", 
    "text_styles", 
    "typing", 
    "vehicleHasSlot", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.BillPopoverButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CUSTOMIZATION_CLEAR", 
    "CUSTOMIZATION_CLEAR_LOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

C11nId(areaId, slotType, regionIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 79, 
  "attribute_names": [
    "_CustomizationBottomPanel__buildCustomizationCarouselDataVO", 
    "_CustomizationBottomPanel__changeMode", 
    "_CustomizationBottomPanel__clearFilter", 
    "_CustomizationBottomPanel__getDecalSlotMessage", 
    "_CustomizationBottomPanel__getFallbackMessage", 
    "_CustomizationBottomPanel__getFilterMessage", 
    "_CustomizationBottomPanel__getItemFilter", 
    "_CustomizationBottomPanel__getItemTabsData", 
    "_CustomizationBottomPanel__getNoAttachementMessage", 
    "_CustomizationBottomPanel__getNoDecalMessage", 
    "_CustomizationBottomPanel__getNoStatTrackersMessage", 
    "_CustomizationBottomPanel__getUnsupportAttachementMessage", 
    "_CustomizationBottomPanel__hideBill", 
    "_CustomizationBottomPanel__makeBillLine", 
    "_CustomizationBottomPanel__makeButton", 
    "_CustomizationBottomPanel__onCacheResync", 
    "_CustomizationBottomPanel__onCarouselFiltered", 
    "_CustomizationBottomPanel__onChangesCanceled", 
    "_CustomizationBottomPanel__onComponentChanged", 
    "_CustomizationBottomPanel__onFilterPopoverClosed", 
    "_CustomizationBottomPanel__onGetItemBackToHand", 
    "_CustomizationBottomPanel__onInstallNextCarouselItem", 
    "_CustomizationBottomPanel__onItemSelected", 
    "_CustomizationBottomPanel__onItemUnselected", 
    "_CustomizationBottomPanel__onItemsInstalled", 
    "_CustomizationBottomPanel__onItemsRemoved", 
    "_CustomizationBottomPanel__onModeChanged", 
    "_CustomizationBottomPanel__onProjectionDecalOnlyOnceHintHidden", 
    "_CustomizationBottomPanel__onProjectionDecalOnlyOnceHintShown", 
    "_CustomizationBottomPanel__onSeasonChanged", 
    "_CustomizationBottomPanel__onSlotSelected", 
    "_CustomizationBottomPanel__onSlotUnselected", 
    "_CustomizationBottomPanel__onTabChanged", 
    "_CustomizationBottomPanel__onVehicleChanged", 
    "_CustomizationBottomPanel__processBillDataPurchaseItems", 
    "_CustomizationBottomPanel__rebuildCarousel", 
    "_CustomizationBottomPanel__refreshHotFilters", 
    "_CustomizationBottomPanel__resetTabs", 
    "_CustomizationBottomPanel__scrollToItem", 
    "_CustomizationBottomPanel__scrollToNewItem", 
    "_CustomizationBottomPanel__setBottomPanelBillData", 
    "_CustomizationBottomPanel__setFooterInitData", 
    "_CustomizationBottomPanel__setNotificationCounters", 
    "_CustomizationBottomPanel__showBill", 
    "_CustomizationBottomPanel__updateHelpMessage", 
    "_CustomizationBottomPanel__updateHints", 
    "_CustomizationBottomPanel__updatePopoverBtn", 
    "_CustomizationBottomPanel__updateSelection", 
    "_CustomizationBottomPanel__updateStageSwitcherVisibility", 
    "_CustomizationBottomPanel__updateStyleLabel", 
    "_CustomizationBottomPanel__updateTabs", 
    "_CustomizationBottomPanel__updateVehiclesSidebarBtn", 
    "_CustomizationBottomPanel__updatefilterFallbackData", 
    "_carouseItemWrapper", 
    "_dispose", 
    "_populate", 
    "blinkCounter", 
    "carouselItems", 
    "eventsCache", 
    "getDp", 
    "getEnabledTabs", 
    "getVisibleTabs", 
    "isItemUnsuitable", 
    "itemsCache", 
    "onEditItem", 
    "onItemIsNewAnimationShown", 
    "onSelectHotFilter", 
    "onSelectItem", 
    "refreshFilterData", 
    "resetFilter", 
    "service", 
    "settingsCore", 
    "showGroupFromTab", 
    "showVehiclesSideBar", 
    "showVideo", 
    "switchMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationBottomPanelMeta.CustomizationBottomPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__buildCustomizationCarouselDataVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__changeMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__clearFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getDecalSlotMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFallbackMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFilterMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoAttachementMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoDecalMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoStatTrackersMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getUnsupportAttachementMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__hideBill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeBillLine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCarouselFiltered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onChangesCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onComponentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, refreshCarousel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onFilterPopoverClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onGetItemBackToHand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onInstallNextCarouselItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reverse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeId, prevModeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSeasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onTabChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__processBillDataPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__rebuildCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__refreshHotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__resetTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToNewItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setBottomPanelBillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setFooterInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setNotificationCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__showBill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHelpMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatePopoverBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStageSwitcherVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStyleLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateVehiclesSidebarBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatefilterFallbackData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._carouseItemWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.blinkCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.carouselItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getDp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getEnabledTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getVisibleTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.isItemUnsuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onEditItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onItemIsNewAnimationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectHotFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, intCD, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.refreshFilterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showGroupFromTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVehiclesSideBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.switchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "as_getDataProviderS", 
    "as_hideBillS", 
    "as_playFilterBlinkS", 
    "as_scrollToSlotS", 
    "as_setBottomPanelInitDataS", 
    "as_setBottomPanelPriceStateS", 
    "as_setBottomPanelTabsDataS", 
    "as_setCarouselDataS", 
    "as_setCarouselFiltersDataS", 
    "as_setCarouselInfoLabelDataS", 
    "as_setFilterDataS", 
    "as_setFilterFallbackDataS", 
    "as_setItemsPopoverBtnEnabledS", 
    "as_setNotificationCountersS", 
    "as_setProjectionDecalHintVisibilityS", 
    "as_setStageSwitcherVisibilityS", 
    "as_setVehiclesSidebarBtnVisibilityS", 
    "as_showBillS", 
    "as_showPopoverBtnS", 
    "as_updateEscHelpMessageS", 
    "onEditItem", 
    "onItemIsNewAnimationShown", 
    "onSelectHotFilter", 
    "onSelectItem", 
    "refreshFilterData", 
    "resetFilter", 
    "showBuyWindow", 
    "showGroupFromTab", 
    "showVehiclesSideBar", 
    "showVideo", 
    "switchMode"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_getDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EXTERIOR", 
    "TO_EXTERIOR", 
    "TO_GARAGE", 
    "TO_THE_VIDEO", 
    "VEHICLES_LIST", 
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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__getSelectedGroupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__initFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__setSelectedGroupIdx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateCarouselData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSwitchers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.clearFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getArrowsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBaseStyleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBookmarskData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getCarouselData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getDependentItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getEnabledTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getFilterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemIndexHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemSizeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getNextItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reverse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getShowSeparatorsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getVisibleTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.hasAppliedFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateFilteredItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.isFilterApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterType, *alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.itemCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.onModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeId, prevModeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.processDependentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.totalItemCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateCarouselFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterType, value, *alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateSelectedGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationModes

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.FilterAliases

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.PROJECTION_DECAL_HINT_SHOWN_FIELD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isProjectionDecalHintShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.checkSlotsFilling

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.comparisonKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.getMultiSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.showVehiclesSidebarDialogWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.vehicleHasSlot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.FilterAliases - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.BillPopoverButtons - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.CustomizationBottomPanelMeta.CustomizationBottomPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__showBill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getUnsupportAttachementMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._carouseItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setNotificationCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showGroupFromTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__clearFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStyleLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onGetItemBackToHand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFilterMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateVehiclesSidebarBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__buildCustomizationCarouselDataVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatefilterFallbackData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatePopoverBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onItemIsNewAnimationShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.refreshFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onInstallNextCarouselItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoAttachementMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__hideBill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__rebuildCarousel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStageSwitcherVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setFooterInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onTabChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onFilterPopoverClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__changeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__resetTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getEnabledTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onComponentChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.switchMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onChangesCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoStatTrackersMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoDecalMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__refreshHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getVisibleTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSeasonChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFallbackMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__processBillDataPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onEditItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeBillLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.isItemUnsuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVehiclesSideBar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setBottomPanelBillData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCarouselFiltered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.carouselItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToNewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getDp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectHotFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHelpMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getDecalSlotMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.onModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__getSelectedGroupIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.hasAppliedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.itemCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createSortCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateSelectedGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateCarouselFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getNextItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.processDependentParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateFilteredItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.clearFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getVisibleTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBaseStyleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.isFilterApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBookmarskData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSwitchers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getArrowsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemIndexHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getEnabledTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__setSelectedGroupIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getShowSeparatorsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getDependentItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__initFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createFilterCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.totalItemCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemSizeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_getDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showBuyWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setStageSwitcherVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showGroupFromTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_showPopoverBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setNotificationCountersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setFilterFallbackDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onItemIsNewAnimationShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.refreshFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselInfoLabelDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setItemsPopoverBtnEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_showBillS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onEditItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setVehiclesSidebarBtnVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setFilterDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onSelectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showVehiclesSideBar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelPriceStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselFiltersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_hideBillS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_scrollToSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setProjectionDecalHintVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_playFilterBlinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onSelectHotFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_updateEscHelpMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.switchMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.FilterTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationViewKeys - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationViewKeys._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__getCarouselState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onTabOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__needToLogFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onPrimaryFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onHintButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.displayString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.bookmarks (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.shouldShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.arrows (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.showSeparators (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.isZeroCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.itemLayoutSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.customization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationModeSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)