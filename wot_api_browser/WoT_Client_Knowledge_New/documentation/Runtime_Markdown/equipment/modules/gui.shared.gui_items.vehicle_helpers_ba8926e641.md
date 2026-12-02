# gui.shared.gui_items.vehicle_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_helpers
- **Objects:** 288
- **Updated:** 2026-12-02 11:16:57

## Objects

### gui.shared.gui_items.vehicle_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "R", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "Vehicle", 
    "absolute_import", 
    "backport", 
    "getRoleIcon", 
    "getRoleMessage", 
    "makeHtmlString", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.R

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

### gui.shared.gui_items.vehicle_helpers.ROLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle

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

### gui.shared.gui_items.vehicle_helpers.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.vehicle_helpers.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

### gui.shared.gui_items.vehicle_helpers.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_helpers.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_helpers.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_helpers.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_helpers.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

### gui.shared.gui_items.vehicle_helpers.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_helpers.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.vehicle_helpers.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.getRoleIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.getRoleMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_helpers.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.vehicle_helpers.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.typeDescr (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasTurrets (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.roleLabel (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.radio (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.lastCrew (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isGroupReady (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isLocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.roleActions (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.consumables (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.settings (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.gun (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.initCrew (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getAnchors (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.clanLock (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.optDevices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.postProgression (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.tags (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._buildCrew (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.searchableUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isSelected (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.mayRent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.miscAttrs (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.setOutfits (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isEvent (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isPurchased (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.chassis (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.bonuses (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._compare (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.canSell (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isWotPlus (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.turret (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isInBattle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.lock (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.type (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.engine (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isInUnit (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.iconContour (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.battleBoosters (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.repairCost (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.discountPercentage (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasConsumables (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isScout (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.restorePrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.longUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isXPToTman (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.setCustomState (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasStyle (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.typeUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.clearCustomState (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasOutfit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isFavorite (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasLockMode (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isObserver (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.unlockedBy (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.canTradeIn (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isExternalRent (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isBroken (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.crew (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRented (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isSecret (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentCompensation (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.name (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.level (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.canTradeOff (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isPremium (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.groupIDs (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isTelecom (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isUnique (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.health (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.invID (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRentable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasShells (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isFullyElite (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.modules (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.outfits (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.iconUnique (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.minRentDuration (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.xp (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.shells (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabled (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isCrewFull (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getState (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAlive (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.compactDescr (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.battleAbilities (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isElite (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isSpecial (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.fuelTank (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentPackages (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.copyCrew (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.crewIndices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._sortByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.hasCrew (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getCustomState (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.modelState (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.role (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isModeHidden (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.icon (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.userName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.installPostProgression (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_helpers.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_helpers.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.shared.gui_items.vehicle_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)