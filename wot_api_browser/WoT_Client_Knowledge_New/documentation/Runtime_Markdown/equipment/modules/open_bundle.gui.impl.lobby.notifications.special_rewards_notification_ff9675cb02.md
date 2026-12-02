# open_bundle.gui.impl.lobby.notifications.special_rewards_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.impl.lobby.notifications.special_rewards_notification
- **Objects:** 124
- **Updated:** 2026-12-02 11:22:20

## Objects

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ATTACHMENTS_TOKEN_NAME", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "IOpenBundleController", 
    "NotificationBase", 
    "SpecialRewardsNotification", 
    "SpecialRewardsNotificationModel", 
    "absolute_import", 
    "args2params", 
    "composeBonuses", 
    "dependency", 
    "findVehicleCD", 
    "getVehicleCDForStyle", 
    "isC11nEnabled", 
    "packBonusModelAndTooltipData", 
    "partial", 
    "replaceNoneKwargsModel", 
    "selectVehicleInHangar", 
    "showHangar", 
    "showStylePreview", 
    "sortBonuses"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ATTACHMENTS_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

attachmentsSet

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModeSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BOTTOM_PANEL", 
    "CAROUSEL", 
    "CONTEXT_MENU", 
    "NOTIFICATION", 
    "PROPERTIES_SHEET", 
    "REWARD_WINDOW", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModes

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationTabs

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, User Interface, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache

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

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_SpecialRewardsNotification__c11nService", 
    "_SpecialRewardsNotification__fillBonuses", 
    "_SpecialRewardsNotification__getAllRewards", 
    "_SpecialRewardsNotification__itemsCache", 
    "_SpecialRewardsNotification__onInventoryUpdate", 
    "_SpecialRewardsNotification__onShowReward", 
    "_SpecialRewardsNotification__openBundle", 
    "_SpecialRewardsNotification__selectVehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getCallbacks", 
    "_getEvents", 
    "_update", 
    "bundleID", 
    "cellRewards", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Progression and Economy

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.bundleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.cellRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getBundleType", 
    "getIsButtonDisabled", 
    "onShowReward", 
    "setBonuses", 
    "setBundleType", 
    "setIsButtonDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBundleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBundleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.findVehicleCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.getVehicleCDForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.isC11nEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.partial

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

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.showStylePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Progression and Economy, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.sortBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

## Relationships

- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.waitForSync (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.items (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.fini (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.init (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.onDisconnected (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase.linkageData (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getPayload (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getCallbacks (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.cellRewards (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.bundleID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonusesType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModeSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.buyItems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFenabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.fini (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.createCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.destroyCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCamouflages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resetHighlighting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.closeCustomization (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyles (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.init (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.showCustomization (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPaints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.selectRegions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.stopHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isOver3dScene (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getHightlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getAnchorParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.startHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getSelectionMode (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFparams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isRegionSelected (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.highlightRegions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByCD (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.sellItem (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundle (Runtime class dictionary)