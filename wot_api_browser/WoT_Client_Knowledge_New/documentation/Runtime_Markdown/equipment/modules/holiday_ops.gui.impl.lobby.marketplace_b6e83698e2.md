# holiday_ops.gui.impl.lobby.marketplace

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.marketplace
- **Objects:** 104
- **Updated:** 2026-12-02 11:19:24

## Objects

### holiday_ops.gui.impl.lobby.marketplace

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/marketplace/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "CollectionName", 
    "CustomizationModes", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "ICustomizationService", 
    "IItemsCache", 
    "MarketplaceConsts", 
    "StyledMode", 
    "_COLLECTIONS_UI_IDS_MAP", 
    "_getItemTypeID", 
    "absolute_import", 
    "adisp_process", 
    "awaitNextFrame", 
    "bonusChecker", 
    "createBonuses", 
    "dependency", 
    "getHOMarketplaceRewardBonuses", 
    "getKitName", 
    "getMarketItemBonusesFromItem", 
    "getMarketRewards", 
    "getNonQuestBonuses", 
    "marketPlaceKeySortOrder", 
    "showStyleFromMarketPlace", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.CollectionName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ASIAN", 
    "ATM", 
    "BRO", 
    "CAT", 
    "CHRISTMAS", 
    "DOG", 
    "FAIRYTALE", 
    "GIFT2", 
    "GIFTSYSTEM", 
    "MEGA", 
    "MODERNWESTERN", 
    "NEWYEAR", 
    "ORIENTAL", 
    "SOVIET", 
    "SURPRISE", 
    "TRADITIONALWESTERN", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.CollectionName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.CollectionName"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.CustomizationModes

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

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache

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

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.gui.impl.lobby.marketplace.MarketplaceConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIONS", 
    "BUY_REWARDS", 
    "CATEGORY_ITEMS", 
    "CATEGORY_NAME", 
    "CHECK_PREV_HO_LEVEL", 
    "CONFIG_NAME", 
    "ITEM_ACTIONS", 
    "ITEM_ID", 
    "ITEM_PRICE", 
    "ITEM_REWARDS", 
    "REWARD_DISCOUNT", 
    "REWARD_SKIP_DUPLICATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode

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

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeAutoRent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.clearStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Store and Purchases

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.isAutoRentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.modifiedStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.originalStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.prolongRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.removeStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace._getItemTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.marketplace.awaitNextFrame

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.bonusChecker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.createBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.getHOMarketplaceRewardBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.marketplace.getKitName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.getMarketItemBonusesFromItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.getMarketRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.marketplace.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.marketplace.marketPlaceKeySortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.marketplace.showStyleFromMarketPlace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.marketplace.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.gui.impl.lobby.marketplace.CollectionName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.CollectionName - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.CollectionName._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.marketplace.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.marketplace.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.marketplace.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.getDependenciesData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._fillOutfits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleProgressionLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._getRequestData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._selectItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeStyleProgressionLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.originalStyle (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAnchorVOs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._onStart (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.isAutoRentEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.getPurchaseItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._onVehicleChangeStarted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAppliedItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._cancelChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._applyItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._installItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeAutoRent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._sellItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsModified (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.clearStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.removeStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsEmpty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode._removeItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.modifiedStyle (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.marketplace.StyledMode.prolongRent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.marketplace.MarketplaceConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)