# gui.impl.lobby.hangar.base.account_styles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.impl.lobby.hangar.base.account_styles
- **Objects:** 117
- **Updated:** 2026-12-02 11:12:04

## Objects

### gui.impl.lobby.hangar.base.account_styles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/base/account_styles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountStyles", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IAccountStyles", 
    "ICustomizationService", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "UPDATES", 
    "absolute_import", 
    "dependency", 
    "take3DStyles", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__updateCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.recalculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.vehiclesWith3DStyles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.account_styles.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IAccountStyles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IAccountStyles"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IAccountStyles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** User Interface, Hangar and Garage, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.account_styles.take3DStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationSerivce)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.AccountStyles.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.AccountStyles.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.AccountStyles.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.AccountStyles.recalculate (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.account_styles.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.account_styles.IAccountStyles.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.IAccountStyles.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.IAccountStyles.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles - **IMPORTS** -> Event (Runtime module namespace reference)