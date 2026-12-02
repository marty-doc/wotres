# holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot
- **Objects:** 86
- **Updated:** 2026-12-02 11:19:17

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_sack_rare_loot.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "HONotification", 
    "HOSackRareLoot", 
    "HoSackRareLootModel", 
    "ICustomizationService", 
    "IItemsCache", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_HONotification__friendController", 
    "_HONotification__hangarSwitchController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowStyle", 
    "_finalize", 
    "_gfNotificationController", 
    "_hoController", 
    "_navigateToNy", 
    "_onLoading", 
    "_showStylePreview", 
    "_update", 
    "currentHangarAcceptable"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._canShowStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

**Additional Topics:** Vehicle Customization, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._showStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

**Additional Topics:** User Interface, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification.currentHangarAcceptable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOSackRareLoot__c11n", 
    "_HOSackRareLoot__getCustomizationItem", 
    "_HOSackRareLoot__getItemTypeID", 
    "_HOSackRareLoot__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getCustomizationItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getIconName", 
    "getItemType", 
    "getRarity", 
    "getUserName", 
    "setAmount", 
    "setIconName", 
    "setItemType", 
    "setRarity", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache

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

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getCustomizationItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getItemTypeID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._canShowStyle (Runtime class dictionary)