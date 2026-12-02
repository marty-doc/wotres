# gui.Scaleform.daapi.view.lobby.storage.blueprints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.blueprints
- **Objects:** 227
- **Updated:** 2026-12-02 11:01:57

## Objects

### gui.Scaleform.daapi.view.lobby.storage.blueprints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/blueprints/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "BasicCriteriesGroup", 
    "BlueprintsStorageCarouselDataProvider", 
    "BlueprintsStorageCarouselFilter", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CriteriesGroup", 
    "EventCriteriesGroup", 
    "ExtendedCriteriesGroup", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IGuiLoader", 
    "IItemsCache", 
    "PredicateCondition", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RequestCriteria", 
    "SFViewLoadParams", 
    "STORAGE", 
    "STORAGE_BLUEPRINTS_CAROUSEL_FILTER", 
    "STORAGE_CONSTANTS", 
    "STORE_CONSTANTS", 
    "StorageCarouselDataProvider", 
    "StorageCarouselFilter", 
    "VIEW_ALIAS", 
    "_BlueprintsCriteriesGroup", 
    "absolute_import", 
    "backport", 
    "blueprintExitEvent", 
    "blueprints_cm_handlers", 
    "blueprints_storage_view", 
    "dependency", 
    "events", 
    "g_techTreeDP", 
    "getShopVehicleIconPath", 
    "getVehicleName", 
    "icons", 
    "iteritems", 
    "makeString", 
    "nations", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_setClassesCriteria", 
    "_setEarnCrystalsCriteria", 
    "_setEliteAndPremiumCriteria", 
    "_setFavoriteVehicleCriteria", 
    "_setFreeXpReserveCriteria", 
    "_setIGRCriteria", 
    "_setLevelsCriteria", 
    "_setNationsCriteria", 
    "_setRentedCriteria", 
    "_setVehicleNameCriteria", 
    "_setXPBonusCriteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setClassesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setEarnCrystalsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setEliteAndPremiumCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setFavoriteVehicleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setFreeXpReserveCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setIGRCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setLevelsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setNationsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setRentedCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setVehicleNameCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setXPBonusCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BlueprintsStorageCarouselDataProvider__formatFragment", 
    "_BlueprintsStorageCarouselDataProvider__formatFragmentProgress", 
    "_BlueprintsStorageCarouselDataProvider__formatFragmentsCost", 
    "_BlueprintsStorageCarouselDataProvider__gui", 
    "_BlueprintsStorageCarouselDataProvider__itemsCache", 
    "_buildVehicle", 
    "_filterByIndices", 
    "_vehicleComparisonKey", 
    "applyFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._BlueprintsStorageCarouselDataProvider__formatFragment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._BlueprintsStorageCarouselDataProvider__formatFragmentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, current, total, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._BlueprintsStorageCarouselDataProvider__formatFragmentsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intelligenceCost, intelligenceIcon, nationalsCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._filterByIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "criteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExtendedCriteriesGroup__availableToUnlock", 
    "_ExtendedCriteriesGroup__canConvert", 
    "_ExtendedCriteriesGroup__itemsCache", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.BasicCriteriesGroup"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup._ExtendedCriteriesGroup__availableToUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup._ExtendedCriteriesGroup__canConvert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria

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

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.STORAGE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 125, 
  "attribute_names": [
    "BLUEPRINTS_BUTTONLABEL_GOTOBLUEPRINTS", 
    "BLUEPRINTS_CARD_ADDITIONAL", 
    "BLUEPRINTS_CARD_CONVERTAVAILABLE", 
    "BLUEPRINTS_CARD_CONVERTREQUIRED", 
    "BLUEPRINTS_CARD_PLUS", 
    "BLUEPRINTS_CAROUSEL_TITLE", 
    "BLUEPRINTS_CHECKBOX_LABEL", 
    "BLUEPRINTS_NATIONBAR_TITLE", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_BODY", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_HEADER", 
    "BLUEPRINTS_NOITEMS_FILL_BODY", 
    "BLUEPRINTS_NOITEMS_FILL_HEADER", 
    "BLUEPRINTS_NOITEMS_RECEIVE_BODY", 
    "BLUEPRINTS_NOITEMS_RECEIVE_HEADER", 
    "BLUEPRINTS_TITLE", 
    "BUTTONDECONSTRUCT_TOOLTIP_BODY", 
    "BUTTONDECONSTRUCT_TOOLTIP_HEADER", 
    "BUTTONLABEL_ACTIVATE", 
    "BUTTONLABEL_PREVIEW", 
    "BUTTONLABEL_REMOVE", 
    "BUTTONLABEL_RESTORE", 
    "BUTTONLABEL_SELECT", 
    "BUTTONLABEL_SELL", 
    "BUTTONSELL_TOOLTIP_BODY", 
    "BUTTONSELL_TOOLTIP_HEADER", 
    "BUTTONUPGRADE_TOOLTIP_BODY", 
    "CARD_ATTACHMENT_HOVER_PARTOFBUNDLE_LABEL", 
    "CARD_CANNOTSELLTITLE", 
    "CARD_VEHICLE_HOVER_MAXADDITIONALPRICELABEL", 
    "CARD_VEHICLE_HOVER_RESTOREAVAILABLELABEL", 
    "CARD_VEHICLE_TRADEOFFPRICELABEL", 
    "CREWBOOKS_FILTERS_NATION", 
    "CREWBOOKS_FILTERS_NATION_ALL", 
    "CREWBOOKS_FILTERS_TITLE", 
    "CREWBOOKS_NOITEMS_INFO", 
    "CUSTOMIZATIONSUITABLEFORALL_LABEL", 
    "CUSTOMIZATIONSUITABLE_LABEL", 
    "CUSTOMIZATION_NOITEMS_NAVIGATIONBUTTON", 
    "CUSTOMIZATION_NOITEMS_TITLE", 
    "CUSTOMIZATION_SECTIONTITLE", 
    "DEVICES_FILTERS_ALL", 
    "DEVICES_FILTERS_DELUXE", 
    "DEVICES_FILTERS_MODERNIZED", 
    "DEVICES_FILTERS_SIMPLE", 
    "DEVICES_FILTERS_TROPHY", 
    "EQUIPMENT_COOLDOWN", 
    "EQUIPMENT_EXTENDEDDESCRIPTION", 
    "FILTER_NORESULTSBTN_LABEL", 
    "FILTER_SOMETIERSONLYMESSAGE", 
    "FILTER_WARNINGMESSAGE", 
    "FORSELL_NOITEMS_TITLE", 
    "FORSELL_SECTIONTITLE", 
    "INHANGAR_FILTERTITLE", 
    "INHANGAR_NOIMAGE", 
    "INHANGAR_NOITEMS_ALLTAB_TITLE", 
    "INHANGAR_NOITEMS_RENTTAB_TITLE", 
    "INHANGAR_NOITEMS_RESTORETAB_TITLE", 
    "INHANGAR_SECTIONTITLE", 
    "INHANGAR_TABS_ALL", 
    "INHANGAR_TABS_RENT", 
    "INHANGAR_TABS_RESTORE", 
    "INVENTORY_FILTERTYPE_CONSUMABLES", 
    "INVENTORY_FILTERTYPE_INSTRUCTIONS", 
    "INVENTORY_FILTERTYPE_OTHER", 
    "MARKEVERYTHING", 
    "MODULECOMPATIBLE_LABEL", 
    "MODULECOMPATIBLE_MOREVEHICLES", 
    "NOTAVAILABLE_NAVIGATIONBUTTON", 
    "NOTAVAILABLE_TITLE", 
    "OFFERS_EXPIRATION", 
    "OFFERS_GIFTAMOUNT", 
    "OFFERS_GIFTSTITLE", 
    "OFFERS_NOITEMS_TITLE", 
    "OFFERS_SECTIONTITLE", 
    "OPTDEVICE_HOVER_EFFECT", 
    "PERSONALRESERVES_ACTIVECOUNTLABEL", 
    "PERSONALRESERVES_CARD_ACTIVATED", 
    "PERSONALRESERVES_CARD_NOTAVAILABLE", 
    "PERSONALRESERVES_DURATIONFILTER_BTN_LABEL", 
    "PERSONALRESERVES_DURATIONFILTER_LABEL", 
    "PERSONALRESERVES_FILTERTITLE", 
    "PERSONALRESERVES_NAVIGATETOSHOPLABEL", 
    "PERSONALRESERVES_NOITEMS_TITLE", 
    "PERSONALRESERVES_SECTIONTITLE", 
    "PERSONALRESERVES_TYPEFILTER_LABEL", 
    "RESTORETIMELEFT_TIMELESS", 
    "SHELLCOMPATIBLE_LABEL", 
    "SHELLCOMPATIBLE_MOREGUNS", 
    "STORAGE_BALANCELABEL", 
    "STORAGE_FILTERTITLE", 
    "STORAGE_NOITEMS_NAVIGATIONBUTTON", 
    "STORAGE_NOITEMS_TITLE", 
    "STORAGE_NOITEMS_TITLESHORT", 
    "STORAGE_SECTIONTITLE", 
    "STORAGE_TABS_ALL", 
    "STORAGE_TABS_CONSUMABLE", 
    "STORAGE_TABS_CREWBOOKS", 
    "STORAGE_TABS_DEVICES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_EQUIPMENT", 
    "STORAGE_TABS_MODULES", 
    "STORAGE_TABS_MODULES_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_MODULES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_SHELLS", 
    "STORAGE_TABS_SHELLS_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_SHELLS_FILTER_TYPE_LABEL", 
    "STORAGE_VEHICLESELECTPOPOVER_LABEL", 
    "STYLEPREVIEW_TOOLTIP", 
    "VEHICLESELECTPOPOVER_NOVEHICLES", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "VEHICLESELECTPOPOVER_VEHICLENAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.STORAGE_BLUEPRINTS_CAROUSEL_FILTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STORAGE_BLUEPRINTS_CAROUSEL_FILTER

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.STORE_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildVehicle", 
    "_getVehicleStats", 
    "_setBaseCriteria", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "load"
  ], 
  "bases": [
    "gui.filters.carousel_filter.SessionCarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselFilter"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BlueprintsCriteriesGroup__hasProgress", 
    "_BlueprintsCriteriesGroup__itemsCache", 
    "getGroupCriteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup._BlueprintsCriteriesGroup__hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup.getGroupCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.blueprintExitEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.getShopVehicleIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.getVehicleName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.blueprints.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RequestCriteria.conditions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._filterByIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._BlueprintsStorageCarouselDataProvider__formatFragmentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._BlueprintsStorageCarouselDataProvider__formatFragmentsCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselDataProvider._BlueprintsStorageCarouselDataProvider__formatFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.STORAGE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup.getGroupCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup._BlueprintsCriteriesGroup__hasProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints._BlueprintsCriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.criteria (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.CriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.blueprints_cm_handlers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.SessionCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BlueprintsStorageCarouselFilter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.blueprints_storage_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition.lookInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.BasicCriteriesGroup (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup._ExtendedCriteriesGroup__availableToUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup._ExtendedCriteriesGroup__canConvert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.ExtendedCriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.StorageCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setClassesCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setEliteAndPremiumCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setVehicleNameCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setRentedCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setIGRCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setFavoriteVehicleCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setLevelsCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setXPBonusCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setNationsCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setFreeXpReserveCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.BasicCriteriesGroup._setEarnCrystalsCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.blueprints.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.blueprints.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.blueprints - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)