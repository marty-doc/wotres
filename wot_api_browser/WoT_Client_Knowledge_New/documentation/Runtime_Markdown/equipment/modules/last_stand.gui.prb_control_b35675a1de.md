# last_stand.gui.prb_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control
- **Objects:** 350
- **Updated:** 2026-12-02 11:21:11

## Objects

### last_stand.gui.prb_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DefaultVehicleAutoSearchHelper", 
    "ILSController", 
    "LSVehicleAutoSearchHelper", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PREBATTLE_TYPE", 
    "REQ_CRITERIA", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "entities", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesLevelsChecker", 
    "itemsCache", 
    "platoonCtrl"
  ], 
  "bases": [
    "gui.prb_control.prb_helpers.IVehicleAutoSearchHelper"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.prb_control.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.prb_control.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.prb_control.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.prb_control.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.prb_control.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.prb_control.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.prb_control.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.prb_control.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.prb_control.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### last_stand.gui.prb_control.LSVehicleAutoSearchHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_LSVehicleAutoSearchHelper__lsCtrl", 
    "getVehiclesLevelsChecker"
  ], 
  "bases": [
    "gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.LSVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.LSVehicleAutoSearchHelper"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.prb_control.REQ_CRITERIA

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

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### last_stand.gui.prb_control.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### last_stand.gui.prb_control.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### last_stand.gui.prb_control.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.prb_control.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### last_stand.gui.prb_control.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.prb_control.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.prb_control.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.prb_control.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.prb_control.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### last_stand.gui.prb_control.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### last_stand.gui.prb_control.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand.gui.prb_control.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- last_stand.gui.prb_control.LSVehicleAutoSearchHelper - **INHERITS** -> gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper (Runtime class __bases__)
- last_stand.gui.prb_control.LSVehicleAutoSearchHelper - **DECLARES_METHOD** -> last_stand.gui.prb_control.LSVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- last_stand.gui.prb_control - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control - **IMPORTS** -> last_stand.gui.prb_control.entities (Runtime module namespace reference)
- last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper - **INHERITS** -> gui.prb_control.prb_helpers.IVehicleAutoSearchHelper (Runtime class __bases__)
- last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper - **DECLARES_METHOD** -> last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- last_stand.gui.prb_control.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.type (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.name (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.level (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.health (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.role (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.prb_control.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.NONE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.SHELL (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.SECRET (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.BADGE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.REQ_CRITERIA.BOOSTER (Runtime class dictionary)