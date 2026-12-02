# gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher
- **Objects:** 117
- **Updated:** 2026-12-02 11:01:14

## Objects

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/progression_styles/stage_switcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CustomizationModes", 
    "ICustomizationService", 
    "IItemsCache", 
    "R", 
    "StageSwitcher", 
    "StageSwitcherMeta", 
    "StageSwitcherModel", 
    "StageSwitcherView", 
    "SwitcherType", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "logging"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.CustomizationModes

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.R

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

**Additional Topics:** Vehicle Customization, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StageSwitcherMeta.StageSwitcherMeta"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcher._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcher"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getCurrentLevel", 
    "getIsBulletsBeforeCurrentDisabled", 
    "getNumberOfBullets", 
    "getSelectedLevel", 
    "getStyleID", 
    "getSwitcherType", 
    "onChange", 
    "setCurrentLevel", 
    "setIsBulletsBeforeCurrentDisabled", 
    "setNumberOfBullets", 
    "setSelectedLevel", 
    "setStyleID", 
    "setSwitcherType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getIsBulletsBeforeCurrentDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getNumberOfBullets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getSwitcherType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setIsBulletsBeforeCurrentDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setNumberOfBullets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setSwitcherType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_StageSwitcherView__customizationService", 
    "_StageSwitcherView__itemsCache", 
    "_StageSwitcherView__onChange", 
    "_StageSwitcherView__onChangesCanceled", 
    "_StageSwitcherView__onItemInstalled", 
    "_StageSwitcherView__onItemsRemoved", 
    "_StageSwitcherView__onModeChanged", 
    "_StageSwitcherView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onChangesCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onItemInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onItemsRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeId, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.SwitcherType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DIGITAL", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.SwitcherType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.SwitcherType"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewFlags"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher._logger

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.g_currentVehicle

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

**Additional Topics:** Vehicle Customization

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewFlags - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherMeta - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getNumberOfBullets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getIsBulletsBeforeCurrentDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getStyleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setSelectedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setNumberOfBullets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setIsBulletsBeforeCurrentDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setStyleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getSwitcherType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.setSwitcherType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherModel.getSelectedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__updateModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onChangesCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcherView._StageSwitcherView__onChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcher - **INHERITS** -> gui.Scaleform.daapi.view.meta.StageSwitcherMeta.StageSwitcherMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.StageSwitcher._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.SwitcherType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.SwitcherType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher.SwitcherType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.progression_styles.stage_switcher - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)