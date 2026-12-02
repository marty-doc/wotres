# gui.customization

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.customization
- **Objects:** 52
- **Updated:** 2026-12-02 11:04:55

## Objects

### gui.customization

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/customization/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ICustomizationService", 
    "constants", 
    "getCustomizationServiceConfig", 
    "service", 
    "shared"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.customization.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.customization.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.customization.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.getCustomizationServiceConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

## Relationships

- gui.customization.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.buyItems (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.fini (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.createCtx (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getStyles (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.init (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getPaints (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getItems (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_PROPERTY** -> gui.customization.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_PROPERTY** -> gui.customization.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getCtx (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.customization.ICustomizationService - **DECLARES_METHOD** -> gui.customization.ICustomizationService.sellItem (Runtime class dictionary)
- gui.customization - **IMPORTS** -> gui.customization.service (Runtime module namespace reference)
- gui.customization - **IMPORTS** -> gui.customization.shared (Runtime module namespace reference)
- gui.customization - **IMPORTS** -> gui.customization.constants (Runtime module namespace reference)