# fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter
- **Objects:** 294
- **Updated:** 2026-12-02 10:59:44

## Objects

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicles_info_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FunRandomVehiclesInfoPresenter", 
    "Vehicle", 
    "VehiclesInfoPresenter", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Python API and Object Model, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles, Vehicle Physics and Movement

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Turrets and Guns, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Turrets and Guns

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Turrets and Guns, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, User Interface, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Animation, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles, Vehicle Physics and Movement

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Turrets and Guns, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Vehicles

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter - **INHERITS** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeDescr (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoReturn (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasTurrets (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcSellPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleLabel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.radio (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentPromotion (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lastCrew (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getShortInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isGroupReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getExtraIconInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActions (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.consumables (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsActive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableShortUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.settings (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.gun (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.initCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestoreAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchors (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__createModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clanLock (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.optDevices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgression (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgressionItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionExists (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWheeledTech (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tags (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._buildCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSelected (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionActive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getNewC11nItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasNationGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.miscAttrs (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setOutfits (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEvent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfitComponent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPurchased (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRepair (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.chassis (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoadFull (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeBigIconResource (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.bonuses (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._compare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.buyPrices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isStorageHidden (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canSell (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWotPlus (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.checkUndamagedState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.turret (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInBattle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getGUIEmblemID (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lock (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCollectible (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.type (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.engine (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupIdx (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInUnit (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconContour (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPerfectCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleBoosters (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.repairCost (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canNotBeSold (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setupLayouts (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getMechanics (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSeasonRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.discountPercentage (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEarnCrystals (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasConsumables (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAwaitingBattle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parserOptDevs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActionsLabels (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToFight (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isScout (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotExists (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.restorePrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getSimilarCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeXpReserve (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBonusCamo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeOfLockingArena (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupNum (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isXPToTman (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquipFull (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoEmpty (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasStyle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBattleTurrets (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.currentSeasonRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearCustomState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftTime (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayPurchase (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFavorite (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconSmall (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLockMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isObserver (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRecentlyRestored (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRentPackages (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.unlockedBy (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeIn (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExternalRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isBroken (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.maxRentDuration (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crew (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRented (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquip (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSecret (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMinSize (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewHidden (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestorePossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUniqueLight (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgressionAvailability (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.dailyXPFactor (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentCompensation (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescr (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremiumIGR (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.name (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomDealOver (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.level (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeOff (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOptionalDevices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPreviewAllowed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRentStyle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremium (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLimitedRestore (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeExchange (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.groupIDs (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecom (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryTime (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnique (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeInAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasModulesToSelect (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.health (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.invID (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsOver (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMaxSize (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftWins (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasShells (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getDescriptor (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.createAppliedOutfits (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFullyElite (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modules (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.outfits (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledForBuy (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUnique (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentDuration (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFull (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getShopIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoad (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.xp (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasDisclaimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInPrebattle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomStateSet (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearPostProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shells (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabled (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestore (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFull (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._mayPurchase (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAlive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parseCompDescr (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.compactDescr (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleAbilities (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isElite (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnrecoverable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOutfitLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fuelTank (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fullDescription (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentPackages (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.copyCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerTag (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crewIndices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._sortByType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasCrew (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEquipmentLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCustomState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.calcCrewBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.activeInNationGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modelState (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.role (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isModeHidden (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentPrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotActive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.icon (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.userName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryState (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBonusCamo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationApplied (Runtime class dictionary)