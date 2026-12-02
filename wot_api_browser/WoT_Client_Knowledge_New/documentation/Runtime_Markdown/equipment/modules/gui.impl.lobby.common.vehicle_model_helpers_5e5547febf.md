# gui.impl.lobby.common.vehicle_model_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.common.vehicle_model_helpers
- **Objects:** 326
- **Updated:** 2026-12-02 11:11:12

## Objects

### gui.impl.lobby.common.vehicle_model_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/vehicle_model_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MechanicsEnum", 
    "MechanicsRank", 
    "Vehicle", 
    "VehicleMechanicModel", 
    "VehicleModel", 
    "clearVehicleMechanicModel", 
    "fillVehicleMechanicModel", 
    "fillVehicleMechanicsArray", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "removeNationFromTechName", 
    "replaceHyphenToUnderscore", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.MechanicsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "UNKNOWN", 
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.MechanicsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.MechanicsEnum"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.MechanicsRank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GOLD", 
    "SILVER", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.MechanicsRank._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.MechanicsRank"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Python API and Object Model, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Turrets and Guns

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, User Interface

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Progression and Economy

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MIN_SPECIAL_PRIORITY", 
    "_initialize", 
    "getHasVideo", 
    "getName", 
    "getPriority", 
    "getRank", 
    "setHasVideo", 
    "setName", 
    "setPriority", 
    "setRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "AT_SPG", 
    "CHINA", 
    "COLLECTOR_VEHICLES_TAG", 
    "CZECH", 
    "EARN_CRYSTALS", 
    "FRANCE", 
    "GERMANY", 
    "HEAVY_TANK", 
    "ITALY", 
    "JAPAN", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "POLAND", 
    "PREMIUM_IGR_TAG", 
    "PREMIUM_TAG", 
    "SPECIAL", 
    "SPG", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "WOT_PLUS_TAG", 
    "_initialize", 
    "getIsPremium", 
    "getLongName", 
    "getName", 
    "getNation", 
    "getRoleKey", 
    "getTags", 
    "getTechName", 
    "getTier", 
    "getType", 
    "getVehicleCD", 
    "setIsPremium", 
    "setLongName", 
    "setName", 
    "setNation", 
    "setRoleKey", 
    "setTags", 
    "setTechName", 
    "setTier", 
    "setType", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getLongName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getRoleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setLongName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setRoleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.vehicle_model_helpers.VehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.clearVehicleMechanicModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.fillVehicleMechanicModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicModel, mechanicItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.fillVehicleMechanicsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicsArray, vehicleItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.removeNationFromTechName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.common.vehicle_model_helpers.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

## Relationships

- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setRoleKey (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getNation (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setType (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setNation (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setTags (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getTier (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getLongName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setLongName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setTier (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getType (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getVehicleCD (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setVehicleCD (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setTechName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getTags (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getTechName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleModel.getRoleKey (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.MechanicsRank - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.common.vehicle_model_helpers.MechanicsRank - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.MechanicsRank._member_type_ (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.common.vehicle_model_helpers.MechanicsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.common.vehicle_model_helpers.MechanicsEnum - **DECLARES_METHOD** -> gui.impl.lobby.common.vehicle_model_helpers.MechanicsEnum._member_type_ (Runtime class dictionary)