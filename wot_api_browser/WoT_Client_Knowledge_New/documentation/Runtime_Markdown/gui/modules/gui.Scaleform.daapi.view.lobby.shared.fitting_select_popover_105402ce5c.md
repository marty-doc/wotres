# gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:55

## Objects

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CommonFittingSelectPopover", 
    "EXTRA_MODULE_INFO", 
    "FITTING_MODULES", 
    "FITTING_TYPES", 
    "FittingItem", 
    "FittingSelectPopoverMeta", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "GUI_ITEM_TYPE_NAMES", 
    "IItemsCache", 
    "ISettingsCore", 
    "ItemsActionsFactory", 
    "MENU", 
    "ModuleFittingSelectPopover", 
    "PopoverLogicProvider", 
    "REQ_CRITERIA", 
    "TOOLTIPS_CONSTANTS", 
    "VehicleDescriptor", 
    "_HangarLogicProvider", 
    "_PARAMS_LISTS", 
    "_POPOVER_FIRST_TAB_IDX", 
    "_POPOVER_SECOND_TAB_IDX", 
    "_PreviewLogicProvider", 
    "_TAB_IDS", 
    "_convertTarget", 
    "_extendByModuleData", 
    "_formatValuesString", 
    "_getInstallReason", 
    "_getStatus", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "fittingSelectModuleExtenders", 
    "formatModuleParamName", 
    "formatParameter", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getItemPricesVOWithReason", 
    "getTypeInfoByName", 
    "i18n", 
    "logging", 
    "params_helper", 
    "shared_events", 
    "str_builder", 
    "text_styles", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_TABS", 
    "_TAB_IDX", 
    "_dispose", 
    "_getCommonData", 
    "_getDescText", 
    "_getInitialTabIndex", 
    "_getTabsData", 
    "_getVehicle", 
    "_populate", 
    "_prepareInitialData", 
    "_saveTabIndex", 
    "setCurrentTab", 
    "setVehicleModule", 
    "showModuleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getInitialTabIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._prepareInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._saveTabIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.showModuleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.EXTRA_MODULE_INFO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extraModuleInfo

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FITTING_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.TARGETS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullyConfigured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isBoughtForAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInitiallyUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.restoreInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "as_updateS", 
    "buyVehicleModule", 
    "listOverlayClosed", 
    "onManageBattleAbilitiesClicked", 
    "setAutoRearm", 
    "setCurrentTab", 
    "setVehicleModule", 
    "showModuleInfo", 
    "upgradeVehicleModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.buyVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.listOverlayClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setAutoRearm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, autoRearm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.showModuleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.upgradeVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, errCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getSlotIndex", 
    "_itemsCache", 
    "_prepareInitialData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._getSlotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._prepareInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PopoverLogicProvider__extendByTypeSpecificData", 
    "_buildCommonModuleData", 
    "_buildList", 
    "_buildModuleData", 
    "_getItemsSortingKey", 
    "_getSpecificCriteria", 
    "_getSuitableItems", 
    "_itemsCache", 
    "_settingsCore", 
    "dispose", 
    "getDevices", 
    "getSelectedIdx", 
    "setModule", 
    "setTab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._PopoverLogicProvider__extendByTypeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleData, vehicleModule)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildCommonModuleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildModuleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, isInstalledInSlot, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getItemsSortingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSpecificCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSuitableItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicle Customization, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildModuleData", 
    "setModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider._buildModuleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, isInstalledInSlot, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider.setModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._POPOVER_FIRST_TAB_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._POPOVER_SECOND_TAB_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildModuleData", 
    "setModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider._buildModuleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, isInstalledInSlot, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider.setModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._convertTarget

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (target, reason)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._extendByModuleData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, vehicleModule, vehDescr, extenders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._formatValuesString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (valuesStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._getInstallReason

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._getStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reason)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._logger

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.formatModuleParamName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.formatParameter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.getItemPricesVOWithReason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reason, *itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.getTypeInfoByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.str_builder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delimiter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getTarget (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayInstall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.inventoryCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.sellPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isForSale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isUnlocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.descriptor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.restoreInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getOverlayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getHighlightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRemovable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.TARGETS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInInventory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getAltPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildCommonModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._PopoverLogicProvider__extendByTypeSpecificData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSpecificCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getItemsSortingKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSuitableItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installTurret (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurst (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getShot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHealth (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.modifications (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.objectSlots (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installModifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasCharge (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._prepareInitialData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._getSlotIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FITTING_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.buyVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.listOverlayClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.upgradeVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setAutoRearm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider.setModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider._buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getInitialTabIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._prepareInitialData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._saveTabIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider.setModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider._buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)