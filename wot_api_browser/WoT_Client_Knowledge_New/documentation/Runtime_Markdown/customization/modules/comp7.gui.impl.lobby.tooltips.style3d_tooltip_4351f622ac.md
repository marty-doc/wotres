# comp7.gui.impl.lobby.tooltips.style3d_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.style3d_tooltip
- **Objects:** 85
- **Updated:** 2026-12-02 10:58:23

## Objects

### comp7.gui.impl.lobby.tooltips.style3d_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/style3d_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "R", 
    "Style3dTooltip", 
    "Style3dTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getSuitableText"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService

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

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Style3dTooltip__c11nService", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleId, vehiclesStr, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getStyleId", 
    "getVehicles", 
    "setStyleId", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl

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

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings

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

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.getSuitableText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getStyleId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setStyleId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)