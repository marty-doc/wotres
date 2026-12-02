# gui.impl.lobby.clan_supply.pages.progression_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.impl.lobby.clan_supply.pages.progression_page
- **Objects:** 167
- **Updated:** 2026-12-02 11:11:04

## Objects

### gui.impl.lobby.clan_supply.pages.progression_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BONUSES_ORDER", 
    "Currency", 
    "DEFAULT_STAGE_ID", 
    "DataNames", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "IWebController", 
    "PointStatus", 
    "ProgressionPage", 
    "ProgressionScreenStatus", 
    "PurchaseProgressionStageCtx", 
    "StageInfoStatus", 
    "StageModel", 
    "StageScreenStatus", 
    "StageStatus", 
    "SubModelPresenter", 
    "_logger", 
    "adisp_process", 
    "composeBonuses", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "fillVehicleModel", 
    "findFirst", 
    "findVehicle", 
    "g_clanCache", 
    "getClanSupplyBonusPacker", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "showVehicleHubOverview", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.Currency"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.Currency"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.Currency"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.DEFAULT_STAGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.DataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.PointStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "PURCHASED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_ProgressionPage__c11nService", 
    "_ProgressionPage__cachedProgressData", 
    "_ProgressionPage__cachedSettingsData", 
    "_ProgressionPage__checkProgressionIsCompleted", 
    "_ProgressionPage__fillStageModel", 
    "_ProgressionPage__fillVehicleModel", 
    "_ProgressionPage__findInitialSelectedStage", 
    "_ProgressionPage__findStyleRewardID", 
    "_ProgressionPage__findVehicleRewardIntCD", 
    "_ProgressionPage__isFindSelectedStageNeeded", 
    "_ProgressionPage__isMainRewardAvailable", 
    "_ProgressionPage__itemsCache", 
    "_ProgressionPage__onBuyStage", 
    "_ProgressionPage__onDataFailed", 
    "_ProgressionPage__onDataReceived", 
    "_ProgressionPage__onPreviewClick", 
    "_ProgressionPage__onRefresh", 
    "_ProgressionPage__onSelectStage", 
    "_ProgressionPage__onStageInfoRefresh", 
    "_ProgressionPage__rewardStyleID", 
    "_ProgressionPage__rewardVehicleIntCD", 
    "_ProgressionPage__selectedStageID", 
    "_ProgressionPage__tooltips", 
    "_ProgressionPage__updateBalance", 
    "_ProgressionPage__updateProgression", 
    "_ProgressionPage__updateStageInfo", 
    "_ProgressionPage__updateState", 
    "_ProgressionPage__validateRewards", 
    "_ProgressionPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__checkProgressionIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillStageModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (stageID, stageSettings, stageProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillVehicleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleModel, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findInitialSelectedStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findStyleRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pointSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findVehicleRewardIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pointSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__isMainRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settingsData, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onBuyStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onPreviewClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onSelectStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onStageInfoRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsData, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateStageInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__validateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Security and Validation

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ERROR", 
    "LOADED", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus._member_type_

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
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestArgs", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AVAILABLE", 
    "PURCHASED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus._member_type_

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
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getIsPremium", 
    "getStatus", 
    "setId", 
    "setIsPremium", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ERROR", 
    "LOADED", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus._member_type_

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
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "OPENED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.StageStatus._member_type_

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
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Python API and Object Model

### gui.impl.lobby.clan_supply.pages.progression_page.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.findVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.clan_supply.pages.progression_page.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.getClanSupplyBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isProgression=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.clan_supply.pages.progression_page.showVehicleHubOverview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

## Relationships

- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageStatus - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.progression_page.PointStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestArgs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateProgression (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onPreviewClick (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onSelectStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__validateRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateStageInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findInitialSelectedStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findVehicleRewardIntCD (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onStageInfoRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__isMainRewardAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillVehicleModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillStageModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findStyleRewardID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__checkProgressionIsCompleted (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onBuyStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.DataNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus._member_type_ (Runtime class dictionary)