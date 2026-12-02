# CurrentVehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/CurrentVehicle
- **Objects:** 350
- **Updated:** 2026-12-02 10:56:48

## Objects

### CurrentVehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/CurrentVehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "AccountSettings", 
    "Area", 
    "BigWorld", 
    "CURRENT_VEHICLE", 
    "CustomizationInvData", 
    "Event", 
    "EventManager", 
    "GUI_ITEM_TYPE", 
    "HeroTankPreviewAppearance", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "ICustomizationService", 
    "IFunRandomController", 
    "IGuiItemsFactory", 
    "IHangarSpace", 
    "IIGRController", 
    "IItemsCache", 
    "IRentalsController", 
    "ItemTags", 
    "LOCKED_OUTFIT", 
    "MENU", 
    "Optional", 
    "PreviewAppearance", 
    "REQ_CRITERIA", 
    "RESTORE_WITH_STYLE", 
    "ROYALE_VEHICLE", 
    "SeasonType", 
    "VEHPREVIEW_CONSTANTS", 
    "Vehicle", 
    "VehicleDescr", 
    "Waiting", 
    "_CachedVehicle", 
    "_CurrentPreviewVehicle", 
    "_CurrentVehicle", 
    "_MODULES_NAMES", 
    "_RegularPreviewAppearance", 
    "absolute_import", 
    "adisp_process", 
    "createState4CurrentVehicle", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_tankActiveCamouflage", 
    "getPreviewInstallerProcessor", 
    "getTimeLeftStr", 
    "i18n", 
    "icons", 
    "isAvailableForVehicle", 
    "isPlayerAccount", 
    "pushMessagesFromResult", 
    "viewvalues"
  ]
}

**Additional Topics:** Vehicles

### CurrentVehicle.Area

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

**Additional Topics:** Vehicles

### CurrentVehicle.CustomizationInvData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DRESSED", 
    "ITEMS", 
    "NOVELTY_DATA", 
    "OUTFITS", 
    "OUTFITS_POOL", 
    "PROGRESSION", 
    "SERIAL_NUMBERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### CurrentVehicle.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### CurrentVehicle.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.EventManager"
}

**Additional Topics:** Events and Handlers, Vehicles

### CurrentVehicle.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.EventManager"
}

**Additional Topics:** Events and Handlers, Vehicles

### CurrentVehicle.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.EventManager"
}

**Additional Topics:** Events and Handlers, Vehicles

### CurrentVehicle.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### CurrentVehicle.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### CurrentVehicle.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### CurrentVehicle.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### CurrentVehicle.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

**Additional Topics:** Turrets and Guns, Vehicles

### CurrentVehicle.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Vehicles

### CurrentVehicle.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IRentalsController"
}

**Additional Topics:** Entities and Components, File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IRentalsController"
}

**Additional Topics:** Entities and Components, File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.IRentalsController"
}

**Additional Topics:** Entities and Components, File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle.Vehicle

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

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### CurrentVehicle.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### CurrentVehicle.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Python API and Object Model, Vehicles, XML and Game Configuration

### CurrentVehicle.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### CurrentVehicle.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### CurrentVehicle.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Clans and Team Play, Vehicles

### CurrentVehicle.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### CurrentVehicle.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### CurrentVehicle.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### CurrentVehicle.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Localization and Text, Vehicles

### CurrentVehicle.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### CurrentVehicle.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### CurrentVehicle.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### CurrentVehicle.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### CurrentVehicle.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### CurrentVehicle.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### CurrentVehicle.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### CurrentVehicle.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### CurrentVehicle.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### CurrentVehicle.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### CurrentVehicle.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### CurrentVehicle.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Events and Handlers, Vehicles

### CurrentVehicle.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### CurrentVehicle.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### CurrentVehicle.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Vehicles

### CurrentVehicle.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Vehicles

### CurrentVehicle.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicles

### CurrentVehicle.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Animation, Vehicles

### CurrentVehicle.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### CurrentVehicle.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Matchmaker and Matchmaking, Vehicles

### CurrentVehicle.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### CurrentVehicle.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### CurrentVehicle.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Progression and Economy, Vehicles

### CurrentVehicle.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** File System and Packages, Resources and Configuration, Vehicles

### CurrentVehicle.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Store and Purchases, Vehicles

### CurrentVehicle.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### CurrentVehicle.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### CurrentVehicle.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### CurrentVehicle.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Resources and Configuration, Vehicles

### CurrentVehicle.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicles

### CurrentVehicle.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

**Additional Topics:** Vehicles

### CurrentVehicle._CurrentPreviewVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_CurrentPreviewVehicle__getPreviewOutfitByStyle", 
    "_CurrentPreviewVehicle__getPreviewVehicle", 
    "_CurrentPreviewVehicle__isNeedToRefreshVehicle", 
    "_CurrentPreviewVehicle__makePreviewVehicleFromStrCD", 
    "_addListeners", 
    "_applyCamouflageTTC", 
    "_c11nService", 
    "_itemsFactory", 
    "_onInventoryUpdate", 
    "_onPostProgressionUpdate", 
    "_onUpdateUnlocks", 
    "_selectVehicle", 
    "defaultItem", 
    "destroy", 
    "getVehiclePreviewType", 
    "hasModulesToSelect", 
    "init", 
    "installComponent", 
    "intCD", 
    "invID", 
    "isHeroTank", 
    "isModified", 
    "isPostProgressionExists", 
    "item", 
    "previewCamouflage", 
    "previewStyle", 
    "refreshModel", 
    "resetAppearance", 
    "selectHeroTank", 
    "selectNoVehicle", 
    "selectVehicle", 
    "updateVehicleDescriptorInModel", 
    "vehicleEntityID"
  ], 
  "bases": [
    "CurrentVehicle._CachedVehicle"
  ]
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewOutfitByStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__makePreviewVehicleFromStrCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleStrCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._onPostProgressionUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._onUpdateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle._selectVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.defaultItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.getVehiclePreviewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.installComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.isHeroTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Vehicles, User Interface

### CurrentVehicle._CurrentPreviewVehicle.isPostProgressionExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.previewCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, camouflage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.previewStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.refreshModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.resetAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.selectHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Vehicles, User Interface

### CurrentVehicle._CurrentPreviewVehicle.selectNoVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### CurrentVehicle._CurrentPreviewVehicle.updateVehicleDescriptorInModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface, Python API and Object Model

### CurrentVehicle.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### CurrentVehicle.g_currentVehicle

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

**Additional Topics:** Vehicles

### CurrentVehicle.getPreviewInstallerProcessor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

## Relationships

- CurrentVehicle.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.EventManager - **DECLARES_PROPERTY** -> CurrentVehicle.EventManager.hasAnyListener (Runtime property descriptor)
- CurrentVehicle.EventManager - **DECLARES_METHOD** -> CurrentVehicle.EventManager.clear (Runtime class dictionary)
- CurrentVehicle.EventManager - **DECLARES_METHOD** -> CurrentVehicle.EventManager.register (Runtime class dictionary)
- CurrentVehicle.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- CurrentVehicle.CustomizationInvData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createTankman (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createBadge (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.clear (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createShell (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory - **DECLARES_METHOD** -> CurrentVehicle.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- CurrentVehicle.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.typeDescr (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAutoReturn (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasTurrets (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._calcSellPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.roleLabel (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.radio (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isRentPromotion (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.lastCrew (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._getShortInfo (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isGroupReady (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getExtraIconInfo (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.roleActions (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.consumables (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentalIsActive (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.searchableShortUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.settings (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.gun (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.initCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isRestoreAvailable (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getAnchors (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__createModules (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.clanLock (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.optDevices (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.postProgression (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.installPostProgressionItem (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isPostProgressionExists (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isWheeledTech (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.tags (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._buildCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.searchableUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isSelected (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isPostProgressionActive (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.mayRent (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getNewC11nItems (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasNationGroup (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.miscAttrs (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.setOutfits (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isEvent (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getOutfitComponent (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isPurchased (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAutoRepair (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.chassis (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isAutoLoadFull (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.typeBigIconResource (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.bonuses (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._compare (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isTelecomRent (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.buyPrices (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isStorageHidden (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.canSell (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.tradeOffPrice (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isWotPlus (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.checkUndamagedState (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.turret (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isInBattle (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getGUIEmblemID (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.lock (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isCollectible (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.type (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.engine (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rotationGroupIdx (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isInUnit (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.iconContour (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getPerfectCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.battleBoosters (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.repairCost (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.canNotBeSold (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.setupLayouts (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getMechanics (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isSeasonRent (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.discountPercentage (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isEarnCrystals (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasConsumables (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAwaitingBattle (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._parserOptDevs (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.roleActionsLabels (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isReadyToFight (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isScout (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isRoleSlotExists (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.restorePrice (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getSimilarCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isFreeXpReserve (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasBonusCamo (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.typeOfLockingArena (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rotationGroupNum (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isCrewLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.longUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isXPToTman (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.setCustomState (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isAutoEquipFull (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAmmoEmpty (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasStyle (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.typeUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasBattleTurrets (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.currentSeasonRent (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.clearCustomState (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentLeftTime (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.mayPurchase (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isFavorite (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.iconSmall (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasLockMode (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isObserver (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isRecentlyRestored (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasRentPackages (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.unlockedBy (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.canTradeIn (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isExternalRent (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isBroken (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.maxRentDuration (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.crew (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isRented (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAutoEquip (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isSecret (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.ammoMinSize (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isCrewHidden (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isRestorePossible (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.iconUniqueLight (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.postProgressionAvailability (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.dailyXPFactor (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentCompensation (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getUnlocksDescr (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isPremiumIGR (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.name (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isTelecomDealOver (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.level (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.canTradeOff (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasOptionalDevices (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getRentPackage (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isPreviewAllowed (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAutoRentStyle (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isPremium (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasLimitedRestore (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isFreeExchange (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.groupIDs (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isTelecom (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentExpiryTime (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentLeftBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isUnique (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isTradeInAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasModulesToSelect (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.health (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.setCustomOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.invID (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentalIsOver (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.ammoMaxSize (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentLeftWins (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isRentable (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasShells (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._getDescriptor (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.createAppliedOutfits (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isFullyElite (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.modules (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.outfits (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getCrewWithSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isDisabledForBuy (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.iconUnique (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.minRentDuration (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAmmoFull (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getShopIcon (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAutoLoad (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.xp (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.hasDisclaimer (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isInPrebattle (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isCustomStateSet (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.clearPostProgression (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.shells (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isDisabled (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.mayRestore (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isRentAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isCrewFull (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._mayPurchase (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getState (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isAlive (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._parseCompDescr (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.compactDescr (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.battleAbilities (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isElite (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isSpecial (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isUnrecoverable (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOutfitLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.fuelTank (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.fullDescription (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentPackages (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.copyCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getDisclaimerTag (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.crewIndices (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._sortByType (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.hasCrew (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isEquipmentLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getCustomState (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.calcCrewBonuses (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.activeInNationGroup (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.modelState (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.role (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isModeHidden (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.minRentPrice (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isRoleSlotActive (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.icon (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.userName (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.installPostProgression (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.shortUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_PROPERTY** -> CurrentVehicle.Vehicle.rentExpiryState (Runtime property descriptor)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.getBonusCamo (Runtime class dictionary)
- CurrentVehicle.Vehicle - **DECLARES_METHOD** -> CurrentVehicle.Vehicle.isRotationApplied (Runtime class dictionary)
- CurrentVehicle.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IRentalsController - **DECLARES_METHOD** -> CurrentVehicle.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- CurrentVehicle.IRentalsController - **DECLARES_METHOD** -> CurrentVehicle.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- CurrentVehicle.IRentalsController - **DECLARES_METHOD** -> CurrentVehicle.IRentalsController.filterRentPackages (Runtime class dictionary)
- CurrentVehicle.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- CurrentVehicle._CurrentPreviewVehicle - **INHERITS** -> CurrentVehicle._CachedVehicle (Runtime class __bases__)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.selectNoVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__makePreviewVehicleFromStrCD (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.getVehiclePreviewType (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.isPostProgressionExists (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.refreshModel (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentPreviewVehicle.intCD (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.hasModulesToSelect (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.previewStyle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.init (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.destroy (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentPreviewVehicle.defaultItem (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentPreviewVehicle.isHeroTank (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._onPostProgressionUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._onUpdateUnlocks (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentPreviewVehicle.invID (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._onInventoryUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._addListeners (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.selectHeroTank (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.previewCamouflage (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.resetAppearance (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.installComponent (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewOutfitByStyle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.updateVehicleDescriptorInModel (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle.isModified (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentPreviewVehicle.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentPreviewVehicle.item (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__isNeedToRefreshVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentPreviewVehicle._applyCamouflageTTC (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.IFunProgressions (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.getSettings (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_PROPERTY** -> CurrentVehicle.IFunRandomController.notifications (Runtime property descriptor)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_PROPERTY** -> CurrentVehicle.IFunRandomController.subModesInfo (Runtime property descriptor)
- CurrentVehicle.IFunRandomController - **DECLARES_PROPERTY** -> CurrentVehicle.IFunRandomController.subscription (Runtime property descriptor)
- CurrentVehicle.IFunRandomController - **DECLARES_PROPERTY** -> CurrentVehicle.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- CurrentVehicle.IFunRandomController - **DECLARES_PROPERTY** -> CurrentVehicle.IFunRandomController.subModesHolder (Runtime property descriptor)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.isEnabled (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.IFunSubscription (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.IFunNotifications (Runtime class dictionary)
- CurrentVehicle.IFunRandomController - **DECLARES_PROPERTY** -> CurrentVehicle.IFunRandomController.progressions (Runtime property descriptor)
- CurrentVehicle.IFunRandomController - **DECLARES_METHOD** -> CurrentVehicle.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- CurrentVehicle - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- CurrentVehicle.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.SeasonType - **DECLARES_METHOD** -> CurrentVehicle.SeasonType.fromArenaKind (Runtime class dictionary)
- CurrentVehicle._RegularPreviewAppearance - **INHERITS** -> CurrentVehicle.PreviewAppearance (Runtime class __bases__)
- CurrentVehicle._RegularPreviewAppearance - **DECLARES_PROPERTY** -> CurrentVehicle._RegularPreviewAppearance.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle._RegularPreviewAppearance - **DECLARES_METHOD** -> CurrentVehicle._RegularPreviewAppearance.refreshVehicle (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.getAnchorParams (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.isModelLoaded (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.removeVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.visibilityMask (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.space (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.init (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.refreshSpace (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.destroy (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.isPremium (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.spaceInited (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.spaceID (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.spacePath (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.spaceLoading (Runtime class dictionary)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.inited (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_PROPERTY** -> CurrentVehicle.IHangarSpace.videoCameraController (Runtime property descriptor)
- CurrentVehicle.IHangarSpace - **DECLARES_METHOD** -> CurrentVehicle.IHangarSpace.updateVehicle (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getNotifications (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getFilterDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setManualData (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getNotificationDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setUIFlag (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getFilterDefaults (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._getValue (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.completeVersionedRules (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setCounters (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getFavorites (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.clearCache (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getCounters (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setNotifications (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._readSection (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getNewbieHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setNewbieHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._readUserSection (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.isCleanPC (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getBattleHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getUIFlag (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getFilter (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.rebindKey (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.convert (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setFavorites (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getSettingsDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setBattleHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setFilter (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getManualData (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings._setValue (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.onSettingsChanging (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.clearVersionedRules (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- CurrentVehicle.AccountSettings - **DECLARES_METHOD** -> CurrentVehicle.AccountSettings.setSessionSettings (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.fightClick (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getQuests (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_PROPERTY** -> CurrentVehicle.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getModeState (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isActive (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController - **DECLARES_METHOD** -> CurrentVehicle.IBattleRoyaleController.getStats (Runtime class dictionary)
- CurrentVehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- CurrentVehicle.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.buyItems (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.setDOFenabled (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.fini (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.createCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.destroyCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getCamouflages (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.resetHighlighting (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.closeCustomization (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getStyles (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.init (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.showCustomization (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getPaints (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.selectRegions (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getItems (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.stopHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_PROPERTY** -> CurrentVehicle.ICustomizationService.isOver3dScene (Runtime property descriptor)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getHightlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getAnchorParams (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.startHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getSelectionMode (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.setDOFparams (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_PROPERTY** -> CurrentVehicle.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getItemByID (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.isRegionSelected (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.highlightRegions (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.getItemByCD (Runtime class dictionary)
- CurrentVehicle.ICustomizationService - **DECLARES_METHOD** -> CurrentVehicle.ICustomizationService.sellItem (Runtime class dictionary)
- CurrentVehicle - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- CurrentVehicle._CachedVehicle - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.selectNoVehicle (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._onPostProgressionUpdate (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.selectVehicle (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.isPresent (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._selectVehicle (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._removeListeners (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._onInventoryUpdate (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._changeDone (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._addListeners (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._onSyncCompleted (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._setChangeCallback (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle._clearChangeCallback (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.refreshModel (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CachedVehicle.intCD (Runtime property descriptor)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.updateVehicleDescriptorInModel (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CachedVehicle.item (Runtime property descriptor)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.init (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CachedVehicle.invID (Runtime property descriptor)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.destroy (Runtime class dictionary)
- CurrentVehicle._CachedVehicle - **DECLARES_METHOD** -> CurrentVehicle._CachedVehicle.isCollectible (Runtime class dictionary)
- CurrentVehicle.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- CurrentVehicle.IItemsCache - **DECLARES_PROPERTY** -> CurrentVehicle.IItemsCache.waitForSync (Runtime property descriptor)
- CurrentVehicle.IItemsCache - **DECLARES_PROPERTY** -> CurrentVehicle.IItemsCache.items (Runtime property descriptor)
- CurrentVehicle.IItemsCache - **DECLARES_PROPERTY** -> CurrentVehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- CurrentVehicle.IItemsCache - **DECLARES_METHOD** -> CurrentVehicle.IItemsCache.update (Runtime class dictionary)
- CurrentVehicle.IItemsCache - **DECLARES_METHOD** -> CurrentVehicle.IItemsCache.fini (Runtime class dictionary)
- CurrentVehicle.IItemsCache - **DECLARES_METHOD** -> CurrentVehicle.IItemsCache.init (Runtime class dictionary)
- CurrentVehicle.IItemsCache - **DECLARES_METHOD** -> CurrentVehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- CurrentVehicle - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- CurrentVehicle.PreviewAppearance - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.PreviewAppearance - **DECLARES_METHOD** -> CurrentVehicle.PreviewAppearance.refreshVehicle (Runtime class dictionary)
- CurrentVehicle.PreviewAppearance - **DECLARES_PROPERTY** -> CurrentVehicle.PreviewAppearance.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- CurrentVehicle._CurrentVehicle - **INHERITS** -> CurrentVehicle._CachedVehicle (Runtime class __bases__)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isUnsuitableToQueue (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isBroken (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isDisabled (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isObserver (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._removeListeners (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.onRentChange (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.getHangarMessage (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isInPrebattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isOnlyForEventBattles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isGroupReady (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isInBattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.init (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isOnlyForEpicBattles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isCrewFull (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.selectGuiVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isDisabledInRent (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isAlive (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._onInventoryUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.onRotationUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._addListeners (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._CurrentVehicle__updateBattleRoyaleData (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isOutfitLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isPremiumIGR (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isReadyToPrebattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isEasyTankEquipEnabled (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isRotationGroupLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentVehicle.item (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isAwaitingBattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isInHangar (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentVehicle.invID (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.selectNoVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.hasCrew (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isCustomizationEnabled (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.onIgrTypeChanged (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isReadyToFight (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isEquipmentLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.getDossier (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isTelecom (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isOnlyForComp7Battles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.refreshModel (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.selectVehicleByCD (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isDisabledInPremIGR (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.destroy (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isAutoEquipFull (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isEvent (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isOnlyForBattleRoyaleBattles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isDisabledInRoaming (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.onLocksUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.getViewState (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentVehicle.strCD (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isWotPlus (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isAutoLoadFull (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._CurrentVehicle__checkPrebattleLockedVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._onPostProgressionUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.updateVehicleDescriptorInModel (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_PROPERTY** -> CurrentVehicle._CurrentVehicle.intCD (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isOptionalDevicesLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle.isClanLock (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle - **DECLARES_METHOD** -> CurrentVehicle._CurrentVehicle._CurrentVehicle__isVehicleSuitable (Runtime class dictionary)
- CurrentVehicle.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.cst_item_ctx_menu (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.boosterInfluenceLocale (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.boosterBonusLocale (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.header_level (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.browser_customtitle (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.nations (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.tank_params (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.datetime_months_full (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.contextmenu (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.tankmen (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.internetProviderTariff (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.denunciation (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.datetime_months (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.loading_battletypes_desc (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.boosterDescriptionLocale (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.datetime_weekdays_short (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.classesShort (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.loading_battletypes (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.getNationTreeTitle (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.internetProviderName (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.boosterTypeLocale (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.levels_roman (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.levels (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.boosterLimitLocale (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.datetime_months_short (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.datetime_weekdays_full (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.moduleinfo_compatible (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.header_vehicletype (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.header_vehicletype_elite (Runtime class dictionary)
- CurrentVehicle.MENU - **DECLARES_METHOD** -> CurrentVehicle.MENU.boosterQualityLocale (Runtime class dictionary)
- CurrentVehicle.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IIGRController - **DECLARES_METHOD** -> CurrentVehicle.IIGRController.getXPFactor (Runtime class dictionary)
- CurrentVehicle.IIGRController - **DECLARES_METHOD** -> CurrentVehicle.IIGRController.getRoomType (Runtime class dictionary)
- CurrentVehicle.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.cancelCallback (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.isOpened (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.rollback (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.show (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.isResumeLocked (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.snapshort (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.close (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.hide (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.getSuspendedWaiting (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.resume (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.isSuspended (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.isVisible (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.suspend (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.getWaiting (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting.getWaitingView (Runtime class dictionary)
- CurrentVehicle.Waiting - **DECLARES_METHOD** -> CurrentVehicle.Waiting._Waiting__getWaiting (Runtime class dictionary)
- CurrentVehicle.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- CurrentVehicle.HeroTankPreviewAppearance - **INHERITS** -> CurrentVehicle.PreviewAppearance (Runtime class __bases__)
- CurrentVehicle.HeroTankPreviewAppearance - **DECLARES_METHOD** -> CurrentVehicle.HeroTankPreviewAppearance.refreshVehicle (Runtime class dictionary)
- CurrentVehicle.HeroTankPreviewAppearance - **DECLARES_PROPERTY** -> CurrentVehicle.HeroTankPreviewAppearance.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- CurrentVehicle.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- CurrentVehicle.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.NONE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.SHELL (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.SECRET (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.BADGE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.ALL (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA - **DECLARES_METHOD** -> CurrentVehicle.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- CurrentVehicle.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- CurrentVehicle.Event - **DECLARES_METHOD** -> CurrentVehicle.Event.clear (Runtime class dictionary)