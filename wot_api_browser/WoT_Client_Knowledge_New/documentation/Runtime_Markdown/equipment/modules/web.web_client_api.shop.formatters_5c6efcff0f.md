# web.web_client_api.shop.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web.web_client_api.shop.formatters
- **Objects:** 350
- **Updated:** 2026-12-02 11:23:44

## Objects

### web.web_client_api.shop.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 102, 
  "attribute_names": [
    "COLOR_TAG_CLOSE", 
    "COLOR_TAG_OPEN", 
    "CREW_SKILL_TO_KPI_NAME_MAP", 
    "Field", 
    "Formatter", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "KPI", 
    "R", 
    "RentType", 
    "SHOP_RENT_SEASON_TYPE_MAP", 
    "SHOP_RENT_TYPE_MAP", 
    "STORE_CONSTANTS", 
    "SeasonRentDuration", 
    "SlotCategories", 
    "Vehicle", 
    "_RENT_DURATION_MAP", 
    "_WHITESPACE_RE", 
    "_formatActionParams", 
    "_formatFloat", 
    "_formatImagePaths", 
    "_formatKPI", 
    "_formatOptDeviceCategories", 
    "_formatOptDeviceEffects", 
    "_formatPrice", 
    "_formatShortUserName", 
    "_formatTags", 
    "_formatTankmanIcons", 
    "_formatTankmanNames", 
    "_formatTankmanNationInfo", 
    "_formatTankmanRank", 
    "_formatTankmanRole", 
    "_formatTechName", 
    "_formatUserName", 
    "_formatVehicleComparingAvailability", 
    "_formatVehicleInfo", 
    "_formatVehicleNationChange", 
    "_formatVehicleOwnership", 
    "_formatVehicleRestore", 
    "_vehicleArtifactsFieldSet", 
    "_vehicleComponentsFieldSet", 
    "_vehicleOptDeviceFieldSet", 
    "absolute_import", 
    "backport", 
    "buyPriceField", 
    "decimal_round", 
    "dependency", 
    "descriptionField", 
    "first", 
    "formatValueToColorTag", 
    "getGroupByVehTypeCompactDescr", 
    "getShortUserName", 
    "getUserName", 
    "i18n", 
    "idField", 
    "imagesField", 
    "inventoryCountField", 
    "isValidVehicleForComparing", 
    "iterVehTypeCDsInNationGroup", 
    "kpiField", 
    "longDescriptionSpecialField", 
    "makeActionFormatter", 
    "makeBattleBoosterFormatter", 
    "makeBoosterFormatter", 
    "makeCrewBooksFormatter", 
    "makeCrewFormatter", 
    "makeCustomizationFormatter", 
    "makeDeviceFormatter", 
    "makeEquipmentFormatter", 
    "makeInstalledEnhancementsFormatter", 
    "makeInventoryEnhancementsFormatter", 
    "makeModuleFormatter", 
    "makePremiumPackFormatter", 
    "makeShellFormatter", 
    "makeShopTankmanFormatter", 
    "makeVehicleFormatter", 
    "nameField", 
    "namedtuple", 
    "nationField", 
    "nationNameField", 
    "nations", 
    "optDeviceCategoriesField", 
    "optDeviceEffectField", 
    "optDeviceGroupName", 
    "re", 
    "replaceImgPrefix", 
    "sellPriceField", 
    "shortDescriptionSpecialField", 
    "tagsField", 
    "techNameField", 
    "time_utils", 
    "typeField", 
    "typeNameField", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.COLOR_TAG_OPEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{colorTagOpen}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Field

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Field(name, getter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "getter", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Field._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Field._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Field object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Field._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Field object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Field.getter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Field.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Formatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Formatter__fields", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Formatter.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Formatter"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.IItemsCache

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

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.R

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

**Additional Topics:** XML and Game Configuration, Client-Server Communication, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.formatters.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.SeasonRentDuration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTIRE_SEASON", 
    "SEASON_CYCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle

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

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles, Vehicle Physics and Movement

### web.web_client_api.shop.formatters.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Turrets and Guns, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Turrets and Guns

### web.web_client_api.shop.formatters.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Turrets and Guns, Vehicles

### web.web_client_api.shop.formatters.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Hangar and Garage, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Events and Handlers

### web.web_client_api.shop.formatters.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Progression and Economy, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Animation, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles, Vehicle Physics and Movement

### web.web_client_api.shop.formatters.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.formatters.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Turrets and Guns, Vehicles

### web.web_client_api.shop.formatters.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters._formatActionParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters._formatFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters._formatImagePaths

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, File System and Packages, Store and Purchases

### web.web_client_api.shop.formatters._formatOptDeviceCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters._formatOptDeviceEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Visual Effects, Store and Purchases

### web.web_client_api.shop.formatters._formatPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters._formatShortUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters._formatTankmanIcons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters._formatTankmanNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters._formatTankmanRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters._formatUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters._formatVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters._formatVehicleOwnership

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters._formatVehicleRestore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.formatters.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.descriptionField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.formatValueToColorTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.getGroupByVehTypeCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.getShortUserName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.idField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.isValidVehicleForComparing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.longDescriptionSpecialField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.makeBattleBoosterFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fittedVehGetter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### web.web_client_api.shop.formatters.makeCrewBooksFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases

### web.web_client_api.shop.formatters.makeCrewFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases

### web.web_client_api.shop.formatters.makeCustomizationFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Hangar and Garage, Store and Purchases

### web.web_client_api.shop.formatters.makeInstalledEnhancementsFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.makeInventoryEnhancementsFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.makeModuleFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.makePremiumPackFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.formatters.makeVehicleFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (includeInventoryFields=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.formatters.nameField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.nationField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.optDeviceCategoriesField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.optDeviceEffectField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Store and Purchases

### web.web_client_api.shop.formatters.optDeviceGroupName

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.replaceImgPrefix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.shortDescriptionSpecialField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.tagsField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.techNameField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.typeField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.formatters.typeNameField

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

## Relationships

- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- web.web_client_api.shop.formatters.Field - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.formatters.Field - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Field.name (Runtime property descriptor)
- web.web_client_api.shop.formatters.Field - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Field._make (Runtime class dictionary)
- web.web_client_api.shop.formatters.Field - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Field._replace (Runtime class dictionary)
- web.web_client_api.shop.formatters.Field - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Field.getter (Runtime property descriptor)
- web.web_client_api.shop.formatters.Field - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Field._asdict (Runtime class dictionary)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.shop.formatters.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.typeDescr (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAutoReturn (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasTurrets (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.roleLabel (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.radio (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isRentPromotion (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.lastCrew (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._getShortInfo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isGroupReady (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getExtraIconInfo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.roleActions (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.consumables (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentalIsActive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.searchableShortUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.settings (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.gun (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.initCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isRestoreAvailable (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getAnchors (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__createModules (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.clanLock (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.optDevices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.postProgression (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.installPostProgressionItem (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isPostProgressionExists (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isWheeledTech (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.tags (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._buildCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.searchableUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isSelected (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isPostProgressionActive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.mayRent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getNewC11nItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasNationGroup (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.miscAttrs (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.setOutfits (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isEvent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isPurchased (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAutoRepair (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.chassis (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isAutoLoadFull (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.typeBigIconResource (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.bonuses (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._compare (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isTelecomRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.buyPrices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isStorageHidden (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.canSell (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.tradeOffPrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isWotPlus (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.checkUndamagedState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.turret (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isInBattle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getGUIEmblemID (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.lock (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isCollectible (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.type (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.engine (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rotationGroupIdx (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isInUnit (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.iconContour (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getPerfectCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.battleBoosters (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.repairCost (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.canNotBeSold (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.setupLayouts (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getMechanics (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.discountPercentage (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isEarnCrystals (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasConsumables (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAwaitingBattle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._parserOptDevs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.roleActionsLabels (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isReadyToFight (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isScout (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isRoleSlotExists (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.restorePrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getSimilarCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isFreeXpReserve (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.typeOfLockingArena (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rotationGroupNum (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isCrewLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.longUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isXPToTman (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.setCustomState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isAutoEquipFull (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAmmoEmpty (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasStyle (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.typeUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasBattleTurrets (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.currentSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.clearCustomState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentLeftTime (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isFavorite (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.iconSmall (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasLockMode (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isObserver (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isRecentlyRestored (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasRentPackages (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.unlockedBy (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.canTradeIn (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isExternalRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isBroken (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.maxRentDuration (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.crew (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isRented (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAutoEquip (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isSecret (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.ammoMinSize (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isCrewHidden (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isRestorePossible (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.iconUniqueLight (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.postProgressionAvailability (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.dailyXPFactor (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentCompensation (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getUnlocksDescr (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isPremiumIGR (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.name (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isTelecomDealOver (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.level (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.canTradeOff (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasOptionalDevices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getRentPackage (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isPreviewAllowed (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAutoRentStyle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isPremium (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasLimitedRestore (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isFreeExchange (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.groupIDs (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isTelecom (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentLeftBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isUnique (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isTradeInAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasModulesToSelect (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.health (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.setCustomOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.invID (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentalIsOver (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.ammoMaxSize (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentLeftWins (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isRentable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasShells (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._getDescriptor (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.createAppliedOutfits (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isFullyElite (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.modules (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.outfits (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getCrewWithSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isDisabledForBuy (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.iconUnique (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.minRentDuration (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAmmoFull (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getShopIcon (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAutoLoad (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.xp (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.hasDisclaimer (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isInPrebattle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isCustomStateSet (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.clearPostProgression (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.shells (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isDisabled (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.mayRestore (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isRentAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isCrewFull (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isAlive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._parseCompDescr (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.compactDescr (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.battleAbilities (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isElite (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isSpecial (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isUnrecoverable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOutfitLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.fuelTank (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.fullDescription (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentPackages (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.copyCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getDisclaimerTag (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.crewIndices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._sortByType (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.hasCrew (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isEquipmentLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getCustomState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.calcCrewBonuses (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.activeInNationGroup (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.modelState (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.role (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isModeHidden (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.minRentPrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isRoleSlotActive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.icon (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.userName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.installPostProgression (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.shortUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.Vehicle.rentExpiryState (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.getBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Vehicle.isRotationApplied (Runtime class dictionary)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters.Formatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.Formatter - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.Formatter.format (Runtime class dictionary)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **IMPORTS** -> re (Runtime module namespace reference)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api.shop.formatters.SeasonRentDuration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.formatters.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.formatters.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.formatters.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.formatters.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.formatters.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.formatters.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.formatters.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- web.web_client_api.shop.formatters.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.name (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.vehicleTypes (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.type (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.KPI.getLongDescriptionR (Runtime class dictionary)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.value (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.specValue (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.isDebuff (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.isPositive (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_PROPERTY** -> web.web_client_api.shop.formatters.KPI.situational (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.KPI.getDescriptionR (Runtime class dictionary)
- web.web_client_api.shop.formatters.KPI - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.KPI.Type (Runtime class dictionary)
- web.web_client_api.shop.formatters.KPI - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.KPI.Name (Runtime class dictionary)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.formatters - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- web.web_client_api.shop.formatters - **IMPORTS** -> nations (Runtime module namespace reference)
- web.web_client_api.shop.formatters.ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.ITEM_TYPES - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.ITEM_TYPES.customization (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES - **DECLARES_METHOD** -> web.web_client_api.shop.formatters.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- web.web_client_api.shop.formatters.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters - **EXPOSES_RUNTIME_INSTANCE** -> web.web_client_api.shop.formatters.Field (Instance found in module global namespace)