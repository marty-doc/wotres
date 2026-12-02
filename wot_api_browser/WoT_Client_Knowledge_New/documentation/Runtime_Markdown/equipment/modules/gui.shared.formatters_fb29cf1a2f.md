# gui.shared.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.formatters
- **Objects:** 191
- **Updated:** 2026-12-02 11:16:27

## Objects

### gui.shared.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/formatters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ActualPrice", 
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "Money", 
    "Optional", 
    "R", 
    "TOOLTIPS", 
    "_checkPriceIsAllowed", 
    "_getFormattedPrice", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "calculateWinRate", 
    "chooseItemPriceVO", 
    "combinations", 
    "currency", 
    "date_time", 
    "decimal_round", 
    "dependency", 
    "division", 
    "formatActionPrices", 
    "formatGoldPrice", 
    "formatPrice", 
    "formatPriceForCurrency", 
    "formatPriceValue", 
    "formatPurchaseItems", 
    "getBWFormatter", 
    "getGlobalRatingFmt", 
    "getItemPricesVO", 
    "getItemPricesVOWithReason", 
    "getItemRestorePricesVO", 
    "getItemSellPricesVO", 
    "getItemUnlockPricesVO", 
    "getMoneyVO", 
    "getMoneyVOWithReason", 
    "getRoleIcon", 
    "getRoleText", 
    "getRoleTextWithIcon", 
    "getRoleTextWithLabel", 
    "getStyle", 
    "getUnlockDiscountXpVO", 
    "i18n", 
    "icons", 
    "int2roman", 
    "logging", 
    "makeHtmlString", 
    "makeString", 
    "moneyWithIcon", 
    "numbers", 
    "plain_text", 
    "ranges", 
    "servers", 
    "tankmen", 
    "text_styles", 
    "time_formatters", 
    "updateActionInViewModel", 
    "vehicle_filters"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.ActualPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_PRICE", 
    "RENT_PRICE", 
    "RESTORE_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.CURRENCIES_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.formatters.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.GUI_ITEM_ECONOMY_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, errCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.formatters.GUI_ITEM_TYPE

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

### gui.shared.formatters.ICustomizationService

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

### gui.shared.formatters.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.formatters.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.shared.formatters.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.formatters.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.formatters.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.formatters.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.formatters.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.formatters.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.formatters.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### gui.shared.formatters.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### gui.shared.formatters.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.IItemsCache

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

### gui.shared.formatters.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.formatters.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.formatters.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.formatters.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.formatters.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.formatters.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.formatters.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.formatters.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.formatters.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.Money"
}

**Additional Topics:** User Interface

### gui.shared.formatters.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.formatters.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.formatters.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.shared.formatters.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.formatters.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.formatters.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.formatters.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.formatters.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.formatters.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.formatters.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.formatters.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.formatters.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.formatters.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.formatters._checkPriceIsAllowed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters._getFormattedPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, isBuying, checkGold)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.formatters.calculateWinRate

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.chooseItemPriceVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (priceType, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.combinations

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

combinations(iterable, r) --> combinations object

Return successive r-length combinations of elements in the iterable.

combinations(range(4), 3) --> (0,1,2), (0,1,3), (0,2,3), (1,2,3)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.combinations.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.combinations"
}

**Additional Topics:** User Interface

### gui.shared.formatters.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.formatActionPrices

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.formatGoldPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.formatPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.formatPriceForCurrency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money, currencyName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.formatters.formatPriceValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.formatPurchaseItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (purchaseItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.formatters.getBWFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getGlobalRatingFmt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (globalRating)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getItemPricesVOWithReason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reason, *itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getItemRestorePricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*prices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.formatters.getItemSellPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sellCurrency, *sellPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getItemUnlockPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*unlockProps)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getMoneyVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (moneyObj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getMoneyVOWithReason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (errorMsg, moneyObj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getRoleIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.getRoleText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roleLabel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.getRoleTextWithIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role, roleLabel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.getRoleTextWithLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role, roleLabel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.getStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.formatters.getUnlockDiscountXpVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unlockProps, xpType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.moneyWithIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.updateActionInViewModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency, actionPriceModel, itemPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- gui.shared.formatters.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.formatters.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.formatters.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.formatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.currency (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.tankmen (Runtime module namespace reference)
- gui.shared.formatters - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.formatters.ActualPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.vehicle_filters (Runtime module namespace reference)
- gui.shared.formatters.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.buyItems (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.fini (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.createCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getStyles (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.init (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getPaints (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getItems (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_PROPERTY** -> gui.shared.formatters.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_PROPERTY** -> gui.shared.formatters.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getCtx (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.shared.formatters.ICustomizationService - **DECLARES_METHOD** -> gui.shared.formatters.ICustomizationService.sellItem (Runtime class dictionary)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.date_time (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.plain_text (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.ranges (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.shared.formatters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.formatters.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.formatters.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.formatters.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.formatters.IItemsCache.items (Runtime property descriptor)
- gui.shared.formatters.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.formatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.formatters.IItemsCache - **DECLARES_METHOD** -> gui.shared.formatters.IItemsCache.update (Runtime class dictionary)
- gui.shared.formatters.IItemsCache - **DECLARES_METHOD** -> gui.shared.formatters.IItemsCache.fini (Runtime class dictionary)
- gui.shared.formatters.IItemsCache - **DECLARES_METHOD** -> gui.shared.formatters.IItemsCache.init (Runtime class dictionary)
- gui.shared.formatters.IItemsCache - **DECLARES_METHOD** -> gui.shared.formatters.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.formatters - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.formatters.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.formatters.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.formatters.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.servers (Runtime module namespace reference)
- gui.shared.formatters.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.Currency - **DECLARES_METHOD** -> gui.shared.formatters.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.formatters.Currency - **DECLARES_METHOD** -> gui.shared.formatters.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.formatters.Currency - **DECLARES_METHOD** -> gui.shared.formatters.Currency.convertExternal (Runtime class dictionary)
- gui.shared.formatters.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.Money - **DECLARES_PROPERTY** -> gui.shared.formatters.Money.gold (Runtime property descriptor)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.getShortage (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.replace (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money._setValue (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.apply (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_PROPERTY** -> gui.shared.formatters.Money.eventCoin (Runtime property descriptor)
- gui.shared.formatters.Money - **DECLARES_PROPERTY** -> gui.shared.formatters.Money.equipCoin (Runtime property descriptor)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.iterallitems (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.getNegative (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.hasMoney (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.get (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_PROPERTY** -> gui.shared.formatters.Money.bpcoin (Runtime property descriptor)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.replaceAll (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.iteritems (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.copy (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_PROPERTY** -> gui.shared.formatters.Money.crystal (Runtime property descriptor)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.getPositive (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.toAbs (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.getCurrency (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.isDefined (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.makeMoney (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.isCompound (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money._Money__convert (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.isSet (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_PROPERTY** -> gui.shared.formatters.Money.currencies (Runtime property descriptor)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.exchange (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.makeFrom (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money._copy (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.toNonNegative (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.toDictsList (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.toSignDict (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_PROPERTY** -> gui.shared.formatters.Money.credits (Runtime property descriptor)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.items (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.toDict (Runtime class dictionary)
- gui.shared.formatters.Money - **DECLARES_METHOD** -> gui.shared.formatters.Money.getSignValue (Runtime class dictionary)
- gui.shared.formatters.combinations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.combinations - **DECLARES_METHOD** -> gui.shared.formatters.combinations.next (Runtime class dictionary)
- gui.shared.formatters - **IMPORTS** -> gui.shared.formatters.numbers (Runtime module namespace reference)