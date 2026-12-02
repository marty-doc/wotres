# gui.customization.shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.customization.shared
- **Objects:** 328
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.customization.shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/customization/shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 112, 
  "attribute_names": [
    "AREA_ID_BY_REGION", 
    "AdditionalPurchaseGroups", 
    "ApplyArea", 
    "Area", 
    "C11N_GUN_APPLY_REGIONS", 
    "C11N_ITEM_TYPE_MAP", 
    "C11N_MASK_REGION", 
    "C11nId", 
    "C11nVehicleListHintChecker", 
    "COMMON_C11N_TYPE_TO_OUTFIT_FIELD_MAP", 
    "CONST_CONTAINER", 
    "CartInfo", 
    "Counter", 
    "Currency", 
    "CustomizationModes", 
    "CustomizationTankPartNames", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "EDITABLE_STYLE_APPLY_TO_ALL_AREAS_TYPES", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "EMPTY_ITEM_ID", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "HighlightingMode", 
    "IAppLoader", 
    "ICustomizationService", 
    "IEventsCache", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "MAX_USERS_PROJECTION_DECALS", 
    "MODE_TO_C11N_TYPE", 
    "Math", 
    "MoneyForPurchase", 
    "NewC11nSectionHintChecker", 
    "Outfit", 
    "PROJECTION_DECAL_FORM_TO_UI_ID", 
    "PROJECTION_DECAL_IMAGE_FORM_TAG", 
    "PROJECTION_DECAL_TEXT_FORM_TAG", 
    "PURCHASE_ITEMS_ORDER", 
    "ProjectionDecalFormTags", 
    "PurchaseItem", 
    "QUANTITY_LIMITED_CUSTOMIZATION_TYPES", 
    "R", 
    "REGIONS_BY_AREA_ID", 
    "REQ_CRITERIA", 
    "SEASONS_CONSTANTS", 
    "SEASONS_ORDER", 
    "SEASON_IDX_TO_TYPE", 
    "SEASON_TYPE_TO_IDX", 
    "SEASON_TYPE_TO_NAME", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SLOT_TYPE_TO_ANCHOR_TYPE_MAP", 
    "SeasonType", 
    "TankPartIndexes", 
    "TankPartNames", 
    "UNBOUND_VEH_KEY", 
    "VIEW_ALIAS", 
    "VehicleC11nFilterHintChecker", 
    "WindowLayer", 
    "ZERO_MONEY", 
    "_ClassicGroupWrapper", 
    "_EDITED_ITEM_ORDER_SHIFT", 
    "_PurchaseItemRecord", 
    "_QuestGroupWrapper", 
    "_logger", 
    "appliedToFromSlotsIds", 
    "backport", 
    "checkIsFirstProgressionDecalOnVehicle", 
    "chooseMode", 
    "containsVehicleBound", 
    "createCustomizationBaseRequestCriteria", 
    "defaultdict", 
    "dependency", 
    "fromHangarVehicleToWorldCoords", 
    "fromWorldCoordsToHangarVehicle", 
    "g_currentVehicle", 
    "getAncestors", 
    "getAvailableRegions", 
    "getBaseStyleItems", 
    "getCustomizationTankPartName", 
    "getGroupHelper", 
    "getInheritors", 
    "getPurchaseGoldForCredits", 
    "getPurchaseMoneyState", 
    "getPurchaseMoneyStateShortage", 
    "getSingleVehicleForCustomization", 
    "getTotalPurchaseInfo", 
    "getVehiclePartByIdx", 
    "getVehicleSlotParams", 
    "isEmpty", 
    "isOutfitVisuallyEmpty", 
    "isTransactionValid", 
    "isVehicleCanBeCustomized", 
    "logging", 
    "namedtuple", 
    "scaffold", 
    "slotsIdsFromAppliedTo", 
    "typing", 
    "validateOutfitComponent", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.AdditionalPurchaseGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STYLES_GROUP_ID", 
    "UNASSIGNED_GROUP_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11N_MASK_REGION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

C11nId(areaId, slotType, regionIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.C11nVehicleListHintChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.C11nVehicleListHintChecker.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.C11nVehicleListHintChecker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CartInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CartInfo(totalPrice, selectedCount, boughtCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "boughtCount", 
    "selectedCount", 
    "totalPrice"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CartInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CartInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CartInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CartInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CartInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CartInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CartInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.CartInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CartInfo.boughtCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.CartInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CartInfo.selectedCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.CartInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CartInfo.totalPrice

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.CartInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Counter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Counter.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Counter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Counter.elements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Counter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Counter.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Counter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Counter.most_common

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Counter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Counter.subtract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Counter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Counter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Counter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.shared.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.CustomizationModes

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.CustomizationTankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "MASK"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartNames"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.GUI_ITEM_TYPE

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

### gui.customization.shared.HIDDEN_CAMOUFLAGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.customization.shared.HighlightingMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMO_REGIONS", 
    "CAMO_REGIONS_SKIP_TURRET", 
    "PAINT_REGIONS", 
    "REPAINT_REGIONS_MERGED", 
    "WHOLE_VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.customization.shared.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.customization.shared.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.customization.shared.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.customization.shared.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### gui.customization.shared.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.customization.shared.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.customization.shared.ICustomizationService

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.customization.shared.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.shared.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.shared.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.shared.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.shared.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.customization.shared.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.customization.shared.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.shared.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.shared.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.shared.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.shared.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.shared.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.shared.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.shared.IExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.IItemsCache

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

### gui.customization.shared.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.MAX_USERS_PROJECTION_DECALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.MoneyForPurchase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ENOUGH", 
    "ENOUGH_WITH_EXCHANGE", 
    "NOT_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.NewC11nSectionHintChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.customization.shared.NewC11nSectionHintChecker.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.NewC11nSectionHintChecker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.customization.shared.Outfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.customization.shared.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.customization.shared.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.customization.shared.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.customization.shared.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.customization.shared.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.customization.shared.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.ProjectionDecalFormTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.PurchaseItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "areaID", 
    "component", 
    "getOrderKey", 
    "group", 
    "isEdited", 
    "isFromInventory", 
    "item", 
    "locked", 
    "price", 
    "progressionLevel", 
    "regionIdx", 
    "selected", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.PurchaseItem.getOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.PurchaseItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA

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

### gui.customization.shared.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.SEASONS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ALL_INDEX", 
    "DESERT", 
    "DESERT_INDEX", 
    "INDICES", 
    "SEASONS", 
    "SUMMER", 
    "SUMMER_INDEX", 
    "WINTER", 
    "WINTER_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.SLOT_DEFAULT_ALLOWED_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.TankPartIndexes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.UNBOUND_VEH_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.VIEW_ALIAS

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

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.customization.shared.VehicleC11nFilterHintChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleC11nFilterHintChecker__appLoader", 
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.VehicleC11nFilterHintChecker.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.VehicleC11nFilterHintChecker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.customization.shared._ClassicGroupWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getGroupID", 
    "getGroupName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared._ClassicGroupWrapper.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared._ClassicGroupWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared._ClassicGroupWrapper.getGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared._ClassicGroupWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared._EDITED_ITEM_ORDER_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared._PurchaseItemRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared._QuestGroupWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getGroupID", 
    "getGroupName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.shared._QuestGroupWrapper.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared._QuestGroupWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.shared._QuestGroupWrapper.getGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared._QuestGroupWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.shared._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.customization.shared.appliedToFromSlotsIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotsIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.checkIsFirstProgressionDecalOnVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD, newItemsCDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.chooseMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, modeId, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.containsVehicleBound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (purchaseItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.createCustomizationBaseRequestCriteria

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.shared.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.fromHangarVehicleToWorldCoords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarVehicleCoords)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.customization.shared.fromWorldCoordsToHangarVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (worldCoords)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.customization.shared.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.getAncestors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD, styleDependencies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.getAvailableRegions

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.getBaseStyleItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.getCustomizationTankPartName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.getGroupHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.getInheritors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD, styleDependencies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.getPurchaseGoldForCredits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.shared.getPurchaseMoneyState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.getPurchaseMoneyStateShortage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.getSingleVehicleForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customization)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.getTotalPurchaseInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (purchaseItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.getVehiclePartByIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, partIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.getVehicleSlotParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.isEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.isOutfitVisuallyEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (oufit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.isTransactionValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (moneyState, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.customization.shared.isVehicleCanBeCustomized

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.shared.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.scaffold

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.slotsIdsFromAppliedTo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appliedTo, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.shared.validateOutfitComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.customization.shared.PurchaseItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.PurchaseItem - **DECLARES_METHOD** -> gui.customization.shared.PurchaseItem.getOrderKey (Runtime class dictionary)
- gui.customization.shared._QuestGroupWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared._QuestGroupWrapper - **DECLARES_METHOD** -> gui.customization.shared._QuestGroupWrapper.getGroupName (Runtime class dictionary)
- gui.customization.shared._QuestGroupWrapper - **DECLARES_METHOD** -> gui.customization.shared._QuestGroupWrapper.getGroupID (Runtime class dictionary)
- gui.customization.shared.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.ApplyArea - **DECLARES_METHOD** -> gui.customization.shared.ApplyArea.getAppliedCount (Runtime class dictionary)
- gui.customization.shared.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.setContainer (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.invalidate (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.setSerialNumber (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.misc (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.diff (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.slots (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.id (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.style (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit._validateVehicle (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit._construct (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.turret (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.getContainer (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.isEmpty (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.removePreview (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.vehicleCD (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.has (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.containers (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.itemsCounter (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.hull (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.chassis (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.modelsSet (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.copy (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.progressionLevel (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.items (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.clear (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.serialNumber (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.gun (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.patch (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.adjust (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.removeStyle (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.slotsData (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.isEqual (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.discard (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.itemsFull (Runtime class dictionary)
- gui.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.customization.shared.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.customization.shared.Outfit - **DECLARES_METHOD** -> gui.customization.shared.Outfit.pack (Runtime class dictionary)
- gui.customization.shared.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.SeasonType - **DECLARES_METHOD** -> gui.customization.shared.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.customization.shared - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.customization.shared.AdditionalPurchaseGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getGroups (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IEventsCache.prefetcher (Runtime property descriptor)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.fini (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IEventsCache.questsProgress (Runtime property descriptor)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getCompensation (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IEventsCache.isStarted (Runtime property descriptor)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.start (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IEventsCache.waitForSync (Runtime property descriptor)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.stop (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.init (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.clear (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getRentAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getEvents (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getActions (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.update (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getItemAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.customization.shared.IEventsCache - **DECLARES_METHOD** -> gui.customization.shared.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.customization.shared - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.customization.shared.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.TankPartNames - **DECLARES_METHOD** -> gui.customization.shared.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.customization.shared.TankPartNames - **DECLARES_METHOD** -> gui.customization.shared.TankPartNames.getIdx (Runtime class dictionary)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.customization.shared.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.customization.shared.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.customization.shared.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.customization.shared.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.customization.shared._PurchaseItemRecord - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.customization.shared.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.TankPartIndexes - **DECLARES_METHOD** -> gui.customization.shared.TankPartIndexes.getName (Runtime class dictionary)
- gui.customization.shared.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.customization.shared.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.C11nVehicleListHintChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.C11nVehicleListHintChecker - **DECLARES_METHOD** -> gui.customization.shared.C11nVehicleListHintChecker.check (Runtime class dictionary)
- gui.customization.shared.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared.VehicleC11nFilterHintChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.VehicleC11nFilterHintChecker - **DECLARES_METHOD** -> gui.customization.shared.VehicleC11nFilterHintChecker.check (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.shared.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.customization.shared._ClassicGroupWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared._ClassicGroupWrapper - **DECLARES_METHOD** -> gui.customization.shared._ClassicGroupWrapper.getGroupName (Runtime class dictionary)
- gui.customization.shared._ClassicGroupWrapper - **DECLARES_METHOD** -> gui.customization.shared._ClassicGroupWrapper.getGroupID (Runtime class dictionary)
- gui.customization.shared.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.customization.shared.NewC11nSectionHintChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.NewC11nSectionHintChecker - **DECLARES_METHOD** -> gui.customization.shared.NewC11nSectionHintChecker.check (Runtime class dictionary)
- gui.customization.shared.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.customization.shared.C11nId - **DECLARES_PROPERTY** -> gui.customization.shared.C11nId.slotType (Runtime property descriptor)
- gui.customization.shared.C11nId - **DECLARES_METHOD** -> gui.customization.shared.C11nId._make (Runtime class dictionary)
- gui.customization.shared.C11nId - **DECLARES_PROPERTY** -> gui.customization.shared.C11nId.areaId (Runtime property descriptor)
- gui.customization.shared.C11nId - **DECLARES_METHOD** -> gui.customization.shared.C11nId._replace (Runtime class dictionary)
- gui.customization.shared.C11nId - **DECLARES_METHOD** -> gui.customization.shared.C11nId._asdict (Runtime class dictionary)
- gui.customization.shared.C11nId - **DECLARES_PROPERTY** -> gui.customization.shared.C11nId.regionIdx (Runtime property descriptor)
- gui.customization.shared - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.customization.shared.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.buyItems (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.fini (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.createCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getStyles (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.init (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getPaints (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getItems (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_PROPERTY** -> gui.customization.shared.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_PROPERTY** -> gui.customization.shared.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.customization.shared.ICustomizationService.sellItem (Runtime class dictionary)
- gui.customization.shared.MoneyForPurchase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared.Currency - **DECLARES_METHOD** -> gui.customization.shared.Currency.currencyExternalName (Runtime class dictionary)
- gui.customization.shared.Currency - **DECLARES_METHOD** -> gui.customization.shared.Currency.currencyInternalName (Runtime class dictionary)
- gui.customization.shared.Currency - **DECLARES_METHOD** -> gui.customization.shared.Currency.convertExternal (Runtime class dictionary)
- gui.customization.shared.CartInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.customization.shared.CartInfo - **DECLARES_PROPERTY** -> gui.customization.shared.CartInfo.totalPrice (Runtime property descriptor)
- gui.customization.shared.CartInfo - **DECLARES_METHOD** -> gui.customization.shared.CartInfo._make (Runtime class dictionary)
- gui.customization.shared.CartInfo - **DECLARES_PROPERTY** -> gui.customization.shared.CartInfo.selectedCount (Runtime property descriptor)
- gui.customization.shared.CartInfo - **DECLARES_METHOD** -> gui.customization.shared.CartInfo._replace (Runtime class dictionary)
- gui.customization.shared.CartInfo - **DECLARES_METHOD** -> gui.customization.shared.CartInfo._asdict (Runtime class dictionary)
- gui.customization.shared.CartInfo - **DECLARES_PROPERTY** -> gui.customization.shared.CartInfo.boughtCount (Runtime property descriptor)
- gui.customization.shared - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.customization.shared.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.customization.shared.defaultdict - **DECLARES_METHOD** -> gui.customization.shared.defaultdict.copy (Runtime class dictionary)
- gui.customization.shared.CustomizationTankPartNames - **INHERITS** -> vehicle_systems.tankStructure.TankPartNames (Runtime class __bases__)
- gui.customization.shared.HighlightingMode - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared.Counter - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.customization.shared.Counter - **DECLARES_METHOD** -> gui.customization.shared.Counter.elements (Runtime class dictionary)
- gui.customization.shared.Counter - **DECLARES_METHOD** -> gui.customization.shared.Counter.update (Runtime class dictionary)
- gui.customization.shared.Counter - **DECLARES_METHOD** -> gui.customization.shared.Counter.most_common (Runtime class dictionary)
- gui.customization.shared.Counter - **DECLARES_METHOD** -> gui.customization.shared.Counter.copy (Runtime class dictionary)
- gui.customization.shared.Counter - **DECLARES_METHOD** -> gui.customization.shared.Counter.subtract (Runtime class dictionary)
- gui.customization.shared.Counter - **DECLARES_METHOD** -> gui.customization.shared.Counter.fromkeys (Runtime class dictionary)
- gui.customization.shared.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.customization.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IItemsCache.waitForSync (Runtime property descriptor)
- gui.customization.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IItemsCache.items (Runtime property descriptor)
- gui.customization.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.customization.shared.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.customization.shared.IItemsCache.update (Runtime class dictionary)
- gui.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.customization.shared.IItemsCache.fini (Runtime class dictionary)
- gui.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.customization.shared.IItemsCache.init (Runtime class dictionary)
- gui.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.customization.shared.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.customization.shared - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.customization.shared.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.CONST_CONTAINER - **DECLARES_METHOD** -> gui.customization.shared.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER - **DECLARES_METHOD** -> gui.customization.shared.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER - **DECLARES_METHOD** -> gui.customization.shared.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER - **DECLARES_METHOD** -> gui.customization.shared.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER - **DECLARES_METHOD** -> gui.customization.shared.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER - **DECLARES_METHOD** -> gui.customization.shared.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.customization.shared.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared.SEASONS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.customization.shared - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.customization.shared.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.changeSpace (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.createBattle (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.attachCursor (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.fini (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.createLobby (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.detachCursor (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.showLobby (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.syncCursor (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.init (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.getApp (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.handleKey (Runtime class dictionary)
- gui.customization.shared.IAppLoader - **DECLARES_METHOD** -> gui.customization.shared.IAppLoader.destroyBattle (Runtime class dictionary)