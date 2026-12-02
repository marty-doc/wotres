# gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover
- **Objects:** 111
- **Updated:** 2026-12-02 11:01:13

## Objects

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/custom_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "C11nId", 
    "C11nPopoverItemData", 
    "CustomPopover", 
    "CustomPopoverDataProvider", 
    "CustomizationDisplayType", 
    "CustomizationItemsPopoverMeta", 
    "ICustomizationService", 
    "ITEM_TYPE_TO_SLOT_TYPE", 
    "POPOVER_SEASONS_ORDER", 
    "R", 
    "SEASONS_ORDER", 
    "SEASON_TYPE_TO_NAME", 
    "SeasonType", 
    "SortableDAAPIDataProvider", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "filter", 
    "g_currentVehicle", 
    "getItemPricesVO", 
    "getSlotDataFromSlot", 
    "isOutfitVisuallyEmpty", 
    "makeHtmlString", 
    "orderKey", 
    "text_styles", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nPopoverItemData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "isBase", 
    "isFromInventory", 
    "isRemovable", 
    "isRemoved", 
    "item", 
    "season", 
    "slotsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CustomPopover__service", 
    "_CustomPopover__setHeader", 
    "_CustomPopover__update", 
    "_dispose", 
    "_populate", 
    "onFilterChanged", 
    "onWindowClose", 
    "remove", 
    "removeAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._CustomPopover__setHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._CustomPopover__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.onFilterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showHistoric, showNonHistoric, showFantastic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, slotIds, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.removeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_CustomPopoverDataProvider__getModifiedItemsData", 
    "_CustomPopoverDataProvider__getNotModifiedItems", 
    "_CustomPopoverDataProvider__getOriginalItemsData", 
    "_CustomPopoverDataProvider__getSeasonGroupVO", 
    "_CustomPopoverDataProvider__makeItemDataVO", 
    "_CustomPopoverDataProvider__service", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "isSkipItem", 
    "rebuildList", 
    "setFantastical", 
    "setHistoric", 
    "setNonHistoric"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getModifiedItemsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getNotModifiedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getOriginalItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getSeasonGroupVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__makeItemDataVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemData, isModified)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.isSkipItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.setFantastical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFantastical)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.setHistoric

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHistoric)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.setNonHistoric

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isNonHistoric)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationDisplayType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_getDPS", 
    "as_setHeaderDataS", 
    "as_showClearMessageS", 
    "onFilterChanged", 
    "remove", 
    "removeAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.as_setHeaderDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.as_showClearMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isClear, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.onFilterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showHistoric, showNonHistoric, showFantastic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, itemsList, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.removeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.R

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.filter"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.getSlotDataFromSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.isOutfitVisuallyEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (oufit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.orderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.C11nPopoverItemData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationDisplayType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.as_showClearMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomizationItemsPopoverMeta.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._CustomPopover__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover.onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopover._CustomPopover__setHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.filter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.filter.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getOriginalItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.setFantastical (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.isSkipItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getNotModifiedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__makeItemDataVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getSeasonGroupVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.setNonHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider._CustomPopoverDataProvider__getModifiedItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.setHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover.CustomPopoverDataProvider.rebuildList (Runtime class dictionary)