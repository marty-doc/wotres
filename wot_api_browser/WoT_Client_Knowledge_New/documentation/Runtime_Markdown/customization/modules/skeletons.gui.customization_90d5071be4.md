# skeletons.gui.customization

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/skeletons.gui.customization
- **Objects:** 53
- **Updated:** 2026-12-02 11:22:46

## Objects

### skeletons.gui.customization

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/customization.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "ICustomizationService", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.customization.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.Event"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.customization.ICustomizationService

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

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Damage and Destruction, Equipment and Consumables, User Interface

### skeletons.gui.customization.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

### skeletons.gui.customization.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### skeletons.gui.customization.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.customization.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.customization.ICustomizationService"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- skeletons.gui.customization.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.buyItems (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.setDOFenabled (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.fini (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.createCtx (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.destroyCtx (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getCamouflages (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.resetHighlighting (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.closeCustomization (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getStyles (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.init (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.showCustomization (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getPaints (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.selectRegions (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getItems (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.stopHighlighter (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_PROPERTY** -> skeletons.gui.customization.ICustomizationService.isOver3dScene (Runtime property descriptor)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getHightlighter (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getAnchorParams (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.startHighlighter (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getSelectionMode (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.setDOFparams (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_PROPERTY** -> skeletons.gui.customization.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getItemByID (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.isRegionSelected (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getCtx (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.highlightRegions (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.getItemByCD (Runtime class dictionary)
- skeletons.gui.customization.ICustomizationService - **DECLARES_METHOD** -> skeletons.gui.customization.ICustomizationService.sellItem (Runtime class dictionary)
- skeletons.gui.customization.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- skeletons.gui.customization.Event - **DECLARES_METHOD** -> skeletons.gui.customization.Event.clear (Runtime class dictionary)
- skeletons.gui.customization - **IMPORTS** -> typing (Runtime module namespace reference)