# gui.shared.gui_items.vehicle_modules

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_modules
- **Objects:** 211
- **Updated:** 2026-12-02 11:16:59

## Objects

### gui.shared.gui_items.vehicle_modules

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_modules.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ChassisMechanicFactory", 
    "ChassisTypes", 
    "Currency", 
    "ENGINE_MECHANIC_DETECTORS", 
    "EngineMechanicFactory", 
    "FITTING_TYPES", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_CLIP", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_LOW_CHARGE_SHOT", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_CLIP", 
    "GUN_DUAL_GUN", 
    "GUN_MECHANIC_DETECTORS", 
    "GUN_TWIN_GUN", 
    "GunMechanicFactory", 
    "ICONS_MASK", 
    "LOW_CHARGE_SHOT", 
    "MODULE_TYPES_ORDER", 
    "MODULE_TYPES_ORDER_INDICES", 
    "ModulesIconNames", 
    "R", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "SHELL_TYPES_ORDER", 
    "SHELL_TYPES_ORDER_INDICES", 
    "STORE_CONSTANTS", 
    "Shell", 
    "ShellMechanicFactory", 
    "VehicleChassis", 
    "VehicleEngine", 
    "VehicleFuelTank", 
    "VehicleGun", 
    "VehicleModule", 
    "VehicleRadio", 
    "VehicleTurret", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "division", 
    "findFirst", 
    "g_paramsCache", 
    "logging", 
    "nations", 
    "replaceHyphenToUnderscore", 
    "typing", 
    "veh_core", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.ChassisTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTO_SIEGE", 
    "DEFAULT", 
    "ON_SPOT_ROTATION_WHEELED", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.Currency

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

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_modules.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_modules.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_modules.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_modules.EngineMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.EngineMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.EngineMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FITTING_TYPES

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.TARGETS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.vehicle_modules.FittingItem.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.fullyConfigured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getBigHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isBoughtForAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isInInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isInitiallyUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.isUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.rentInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.restoreInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.FittingItem.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GUN_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GunMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.GunMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.GunMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.ICONS_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/%(type)s/%(subtype)s%(unicName)s.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

14

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.ModulesIconNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CHASSIS", 
    "ENGINE", 
    "GUN", 
    "RADIO", 
    "TURRET", 
    "WHEELED_CHASSIS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_modules.SHELL_MECHANICS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.STORE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_count", 
    "_getAltPrice", 
    "_getFormatLongUserName", 
    "_getShortInfoKey", 
    "_sortByType", 
    "count", 
    "defaultLayoutValue", 
    "getAdvancedTooltipKey", 
    "getBonusIcon", 
    "getGUIEmblemID", 
    "getShellMechanicItems", 
    "getShopIcon", 
    "icon", 
    "isDamageMutable", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernMechanics", 
    "isNonPiercingDamageMechanics", 
    "level", 
    "longUserName", 
    "longUserNameAbbr", 
    "mechanics", 
    "type"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell._getFormatLongUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.count

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.defaultLayoutValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.getAdvancedTooltipKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.getShellMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.isDamageMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.isModernMechanics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.isNonPiercingDamageMechanics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, User Interface, Penetration and Ricochets

### gui.shared.gui_items.vehicle_modules.Shell.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.longUserNameAbbr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.mechanics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.Shell.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.ShellMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.ShellMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.ShellMechanicFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleChassis

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_getShortInfoKey", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getShopIcon", 
    "hasAutoSiege", 
    "hasMechanic", 
    "iconName", 
    "isInstalled", 
    "isWheeledChassis", 
    "isWheeledOnSpotRotationChassis"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.hasAutoSiege

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledChassis

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledOnSpotRotationChassis

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_modules.VehicleEngine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "getConflictedEquipments", 
    "getInstalledVehicles", 
    "hasMechanic", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleEngine.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleEngine.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleEngine.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleEngine.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleEngine.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleFuelTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getInstalledVehicles", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_modules.VehicleFuelTank.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleFuelTank"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_modules.VehicleFuelTank.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleFuelTank"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_modules.VehicleGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun._getDefaultAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun._getMaxAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.defaultAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.vehicle_modules.VehicleGun.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.getReloadingType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadableWithBoost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoShoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isClipGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isDamageMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isLowChargeShotGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isNonPiercingDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** Damage and Destruction, User Interface, Penetration and Ricochets, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.isTwinGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.maxAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleGun.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_sortByType", 
    "_vehicleModuleDescriptor", 
    "descriptor", 
    "getBonusIcon", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getModuleMechanicItems", 
    "getShopIcon", 
    "icon", 
    "iconName"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.vehicle_modules.VehicleModule.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule.getModuleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleModule.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleRadio

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleRadio.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleRadio"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleRadio.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleRadio"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleRadio.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleRadio"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleTurret

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isGunCarriage", 
    "isInstalled", 
    "mayInstall"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleTurret.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleTurret.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleTurret.isGunCarriage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleTurret.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_modules.VehicleTurret.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_modules._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.shared.gui_items.vehicle_modules.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_modules.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.vehicle_modules.ChassisTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleRadio - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleRadio - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleRadio.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleRadio - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleRadio.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleRadio - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleRadio.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.TARGETS (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleModule.getModuleMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleModule.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleModule.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleModule._sortByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleModule.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleModule.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleModule.descriptor (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleModule.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleModule.icon (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.GunMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.GunMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.GunMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleFuelTank - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleFuelTank - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleFuelTank.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleFuelTank - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleFuelTank.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.mechanics (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.isModernMechanics (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell._getFormatLongUserName (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.isNonPiercingDamageMechanics (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.icon (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.count (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.getShellMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.level (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell._sortByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.longUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.longUserNameAbbr (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Shell.getAdvancedTooltipKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.Shell.type (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.ShellMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ShellMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.ShellMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.EngineMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.EngineMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.EngineMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_modules - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules.VehicleTurret - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleTurret.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleTurret - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleTurret.isGunCarriage (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleTurret - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleTurret.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleTurret.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleTurret.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleGun.userType (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isClipGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleGun.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isDualGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleEngine - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleEngine.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleEngine.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleEngine.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleEngine.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleEngine.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.hasAutoSiege (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledOnSpotRotationChassis (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledChassis (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FITTING_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_modules.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ModulesIconNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)