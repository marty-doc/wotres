# gui.lootbox_system.base.views_loaders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.lootbox_system.base.views_loaders
- **Objects:** 170
- **Updated:** 2026-12-02 11:14:33

## Objects

### gui.lootbox_system.base.views_loaders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lootbox_system/base/views_loaders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "CustomizationModes", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IGuiLoader", 
    "IItemsCache", 
    "R", 
    "REQ_CRITERIA", 
    "SoftException", 
    "StyledMode", 
    "TYPE_CHECKING", 
    "VIEW_ALIAS", 
    "ViewID", 
    "Views", 
    "_logger", 
    "currentHangarIsBattleRoyale", 
    "dependency", 
    "findActiveWindow", 
    "first", 
    "getIntroVideoUrl", 
    "getIsShowIntro", 
    "getShopOverlayUrl", 
    "getVehicleForStyle", 
    "hideItemPreview", 
    "hideVehiclePreview", 
    "logging", 
    "openShop", 
    "registerViewsLoaders", 
    "selectVehicleInHangar", 
    "showAutoOpen", 
    "showBrowserOverlayView", 
    "showCustomizationHangar", 
    "showInfo", 
    "showIntro", 
    "showItemPreview", 
    "showMain", 
    "showShop", 
    "showStylePreview", 
    "showVehiclePreviewWithoutBottomPanel", 
    "showVehicleStylePreview", 
    "unregisterViewsLoaders"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.CustomizationModes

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

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.GUI_ITEM_TYPE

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.ICustomizationService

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

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.lootbox_system.base.views_loaders.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ICustomizationService"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.lootbox_system.base.views_loaders.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IGuiLoader"
}

**Additional Topics:** Platform and System Integration

### gui.lootbox_system.base.views_loaders.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.lootbox_system.base.views_loaders.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Crew and Skills, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.lootbox_system.base.views_loaders.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### gui.lootbox_system.base.views_loaders.StyledMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "STYLE_SLOT", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_onStart", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_sellItem", 
    "_settingsCore", 
    "changeAutoRent", 
    "changeStyleProgressionLevel", 
    "clearStyle", 
    "getDependenciesData", 
    "getPurchaseItems", 
    "getStyleInfo", 
    "getStyleProgressionLevel", 
    "isAutoRentEnabled", 
    "modifiedStyle", 
    "originalStyle", 
    "prolongRent", 
    "removeStyle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Vehicle Customization

### gui.lootbox_system.base.views_loaders.StyledMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.changeAutoRent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.changeStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.clearStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.getStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.getStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.isAutoRentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.modifiedStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.originalStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.prolongRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.StyledMode.removeStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.views_loaders.ViewID"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders._logger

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### gui.lootbox_system.base.views_loaders.currentHangarIsBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.lootbox_system.base.views_loaders.findActiveWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.lootbox_system.base.views_loaders.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.getIntroVideoUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.getIsShowIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.getShopOverlayUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.views_loaders.getVehicleForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.hideItemPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.hideVehiclePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (back=True, close=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.views_loaders.openShop

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.views_loaders.registerViewsLoaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showAutoOpen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName, rewards, boxes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showCustomizationHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.lootbox_system.base.views_loaders.showInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showItemPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showMain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.views_loaders.showStylePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.showVehiclePreviewWithoutBottomPanel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.lootbox_system.base.views_loaders.showVehicleStylePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.lootbox_system.base.views_loaders.unregisterViewsLoaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.lootbox_system.base.views_loaders.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.buyItems (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.fini (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.createCtx (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getStyles (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.init (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getPaints (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getItems (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getCtx (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ICustomizationService - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ICustomizationService.sellItem (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.ViewID - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.ViewID._member_type_ (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.views_loaders.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IItemsCache.waitForSync (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IItemsCache.items (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.IItemsCache.update (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.IItemsCache.fini (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.IItemsCache.init (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.getDependenciesData (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._fillOutfits (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.getStyleProgressionLevel (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._getRequestData (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._selectItem (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.changeStyleProgressionLevel (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.StyledMode.originalStyle (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._getAnchorVOs (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._onStart (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.isAutoRentEnabled (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.getPurchaseItems (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._getAppliedItems (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._cancelChanges (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._applyItems (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.getStyleInfo (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._installItem (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.changeAutoRent (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._sellItem (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._isOutfitsModified (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.clearStyle (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.removeStyle (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._isOutfitsEmpty (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode._removeItem (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.StyledMode.modifiedStyle (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.StyledMode - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.StyledMode.prolongRent (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lootbox_system.base.views_loaders - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.lootbox_system.base.views_loaders - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.views_loaders.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.REQ_CRITERIA - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.scale (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.formatters (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.IGuiLoader.fini (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_METHOD** -> gui.lootbox_system.base.views_loaders.IGuiLoader.init (Runtime class dictionary)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.lootbox_system.base.views_loaders.IGuiLoader - **DECLARES_PROPERTY** -> gui.lootbox_system.base.views_loaders.IGuiLoader.tutorial (Runtime property descriptor)