# holiday_ops.helpers.ho_marketplace_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_marketplace_helper
- **Objects:** 128
- **Updated:** 2026-12-02 11:19:43

## Objects

### holiday_ops.helpers.ho_marketplace_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_marketplace_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "ICustomizationService", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "MarketplaceConsts", 
    "_getItemTypeID", 
    "absolute_import", 
    "bonusChecker", 
    "calcMarketplaceItemDiscount", 
    "dependency", 
    "getCollectionCompleteInfo", 
    "getCollectionReceivedCount", 
    "getHOMarketplaceConfig", 
    "isCollectionItemReceived", 
    "isCollectionReceived", 
    "typing", 
    "viewitems"
  ]
}

### holiday_ops.helpers.ho_marketplace_helper.GUI_ITEM_TYPE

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

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Progression and Economy

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Progression and Economy

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Graphics and Rendering

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Graphics and Rendering

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache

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

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IItemsCache"
}

**Additional Topics:** Vehicles

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IItemsCache"
}

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IItemsCache"
}

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IItemsCache"
}

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IItemsCache"
}

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IItemsCache"
}

### holiday_ops.helpers.ho_marketplace_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_marketplace_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_marketplace_helper.MarketplaceConsts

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

### holiday_ops.helpers.ho_marketplace_helper._getItemTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_marketplace_helper.bonusChecker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_marketplace_helper.calcMarketplaceItemDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_marketplace_helper.getCollectionCompleteInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_marketplace_helper.getCollectionReceivedCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_marketplace_helper.getHOMarketplaceConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_marketplace_helper.isCollectionItemReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_marketplace_helper.isCollectionReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (yearName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_marketplace_helper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_marketplace_helper.MarketplaceConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_marketplace_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_marketplace_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_marketplace_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_marketplace_helper.IItemsCache.onDisconnected (Runtime class dictionary)