# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:27

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_parameters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "CMP_HIDDEN_PARAMETERS", 
    "CONFIGURATION_TYPES", 
    "CrewTypes", 
    "FORMAT_SETTINGS", 
    "IVehCompareView", 
    "IVehicleComparisonBasket", 
    "PARAMS_NORMALIZATION_MAP", 
    "PARAM_STATE", 
    "SHOT_DISPERSION_ANGLE", 
    "TEMPERATURE_AVG_DAMAGE_PER_MINUTE", 
    "TEMPERATURE_RELOAD_TIME", 
    "VEH_COMPARE", 
    "VehCompareBasketParamsCache", 
    "VehParamsBaseGenerator", 
    "Vehicle", 
    "VehicleParams", 
    "VehicleState", 
    "VehiclesComparator", 
    "_BestParamsDict", 
    "_CMP_FORMAT_SETTINGS", 
    "_COLOR_SCHEMES", 
    "_CmpVehicleParams", 
    "_DELTA_PARAM_COLOR_SCHEME", 
    "_HEADER_PARAM_COLOR_SCHEME", 
    "_HEADER_PARAM_NO_COLOR_SCHEME", 
    "_NO_COLOR_SCHEMES", 
    "_PARAM_COLOR_SCHEME", 
    "_PARAM_NO_COLOR_SCHEME", 
    "_VehCompareParametersData", 
    "_VehParamsValuesGenerator", 
    "_generateFormatSettings", 
    "_hasNormalizeParameters", 
    "_reCalcBestParameters", 
    "absolute_import", 
    "backport", 
    "clipFireRatePreprocessor", 
    "cmp_helpers", 
    "copy", 
    "dependency", 
    "formatters", 
    "getParamExtendedData", 
    "getUndefinedParam", 
    "isValidEmptyValue", 
    "iteritems", 
    "rateParameterState", 
    "shotDispersionAnglePreprocessor", 
    "tankmen", 
    "text_styles", 
    "typing", 
    "updateCrewBonus", 
    "vehicle_adjusters"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.CrewTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getExtraParams", 
    "_getHighlightType", 
    "_isExtraParamEnabled", 
    "_isHiddenBooster", 
    "_makeAdvancedParamVO", 
    "_makeExtraAdditionalBlock", 
    "_makeExtraParamVO", 
    "_makeLineSeparator", 
    "_makeSeparator", 
    "_makeSimpleParamBottomVO", 
    "_makeSimpleParamHeaderVO", 
    "getFormattedParams", 
    "processDiffParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._getExtraParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator, groupName, diffParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._isHiddenBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, extraParamName, paramValue, installedBoosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeAdvancedParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeExtraAdditionalBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramID, parentID, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeExtraParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeLineSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeSimpleParamBottomVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeSimpleParamHeaderVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, isOpen, comparator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator.getFormattedParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator.processDiffParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 139, 
  "attribute_names": [
    "_VehicleParams__adjustmentCoefficient", 
    "_VehicleParams__calcClipFireRate", 
    "_VehicleParams__calcClipFireRateSituational", 
    "_VehicleParams__calcParamWithSkillFactorAmp", 
    "_VehicleParams__calcRealChassisRepairTime", 
    "_VehicleParams__calcReloadTime", 
    "_VehicleParams__calculateCircularVisionRadius", 
    "_VehicleParams__calculateDamageOrPiercingRandom", 
    "_VehicleParams__currentShot", 
    "_VehicleParams__getChassisPhysics", 
    "_VehicleParams__getEnginePhysics", 
    "_VehicleParams__getEnginePower", 
    "_VehicleParams__getFactorValueFromSkill", 
    "_VehicleParams__getGunYawLimits", 
    "_VehicleParams__getInvisibilityValues", 
    "_VehicleParams__getKpiValueFromSkillConfig", 
    "_VehicleParams__getPitchLimitsValues", 
    "_VehicleParams__getRealSpeedLimit", 
    "_VehicleParams__getSwitchOffTime", 
    "_VehicleParams__getSwitchOnTime", 
    "_VehicleParams__getTerrainResistanceFactors", 
    "_VehicleParams__hasAutoReload", 
    "_VehicleParams__hasBurst", 
    "_VehicleParams__hasClipGun", 
    "_VehicleParams__hasDualGun", 
    "_VehicleParams__hasHydraulicSiegeMode", 
    "_VehicleParams__hasTurboshaftSwitchMode", 
    "_VehicleParams__hasTurret", 
    "_VehicleParams__hasTwinGun", 
    "_VehicleParams__hasUnlimitedClipGun", 
    "_VehicleParams__hasUnsupportedSwitchMode", 
    "_VehicleParams__hasVehicleMechanic", 
    "_VehicleParams__hasWheeledSwitchMode", 
    "_VehicleParams__mapGrounds", 
    "_VehicleParams__shotDispersionAngle", 
    "_VehicleParams__speedLimits", 
    "_getVehicleDescriptor", 
    "aimingTime", 
    "aimingTimeSituational", 
    "artNotificationDelayFactor", 
    "artNotificationDelayFactorSituational", 
    "autoReloadTime", 
    "autoReloadTimeSituational", 
    "autoShootClipFireRate", 
    "autoShootClipFireRateSituational", 
    "avgDamage", 
    "avgDamagePerMinute", 
    "avgDamagePerMinuteSituational", 
    "avgDamagePerSecond", 
    "avgPiercingPower", 
    "burstFireRate", 
    "chargeTime", 
    "chassisRepairTime", 
    "chassisRepairTimeSituational", 
    "chassisRotationSpeed", 
    "circularVisionRadius", 
    "circularVisionRadiusSituational", 
    "clipFireRate", 
    "clipFireRateSituational", 
    "continuousShotsPerMinute", 
    "damage", 
    "damagedModulesDetectionTime", 
    "damagedModulesDetectionTimeSituational", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "enginePower", 
    "enginePowerPerTon", 
    "explosionRadius", 
    "fireExtinguishingRate", 
    "getAllDataDict", 
    "getBonuses", 
    "getParamsDict", 
    "getPenalties", 
    "gunYawLimits", 
    "hullArmor", 
    "invisibilityFactorAtShot", 
    "invisibilityMovingFactor", 
    "invisibilityStillFactor", 
    "maxHealth", 
    "maxMutableDamage", 
    "maxPiercingPower", 
    "maxSteeringLockAngle", 
    "mechanicsReloadDelay", 
    "minMutableDamage", 
    "minPiercingPower", 
    "piercingPower", 
    "pitchLimits", 
    "radioDistance", 
    "relativeArmor", 
    "relativeCamouflage", 
    "relativeMobility", 
    "relativePower", 
    "relativeVisibility", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSecsSituational", 
    "reloadTimeSituational", 
    "rocketAccelerationEnginePower", 
    "rocketAccelerationReuseAndDuration", 
    "rocketAccelerationSpeedLimits", 
    "shellLoadingTime", 
    "shellLoadingTimeSituational", 
    "shotDispersionAngle", 
    "shotDispersionAngleSituational", 
    "softGroundFactor", 
    "speedLimits", 
    "stunMaxDuration", 
    "stunMinDuration", 
    "switchOffTime", 
    "switchOnTime", 
    "switchTime", 
    "temperatureAvgDamagePerMinute", 
    "temperatureReloadTime", 
    "turboshaftBurstFireRate", 
    "turboshaftEnginePower", 
    "turboshaftInvisibilityMovingFactor", 
    "turboshaftInvisibilityStillFactor", 
    "turboshaftSpeedModeSpeed", 
    "turboshaftSwitchOffTime", 
    "turboshaftSwitchOnTime", 
    "turboshaftSwitchTime", 
    "turretArmor", 
    "turretRotationSpeed", 
    "turretYawLimits", 
    "twinGunSwitchFireModeTime", 
    "twinGunTopSpeed", 
    "vehicleEnemySpottingTime", 
    "vehicleGunShotDispersionTurretRotation", 
    "vehicleWeight", 
    "wheelRiseSpeed", 
    "wheeledSpeedModeSpeed", 
    "wheeledSwitchOffTime", 
    "wheeledSwitchOnTime", 
    "wheeledSwitchTime", 
    "wheelsRotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__adjustmentCoefficient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcClipFireRate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcClipFireRateSituational

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcRealChassisRepairTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calculateCircularVisionRadius

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__currentShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getChassisPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getEnginePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getEnginePower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, power)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getFactorValueFromSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName, argName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getGunYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getInvisibilityValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemDescription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getKpiValueFromSkillConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getPitchLimitsValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getRealSpeedLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getSwitchOffTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getSwitchOnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getTerrainResistanceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasAutoReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasClipGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasDualGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasHydraulicSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasTurboshaftSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasTwinGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasUnlimitedClipGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasUnsupportedSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasVehicleMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasWheeledSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__mapGrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__shotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__speedLimits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.aimingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.aimingTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.artNotificationDelayFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.artNotificationDelayFactorSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoReloadTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoShootClipFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoShootClipFireRateSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamagePerMinuteSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamagePerSecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.burstFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chargeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chassisRepairTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chassisRepairTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chassisRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.circularVisionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.circularVisionRadiusSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.clipFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.clipFireRateSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.continuousShotsPerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.damage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.damagedModulesDetectionTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.damagedModulesDetectionTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.dualAccuracyAfterShotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.dualAccuracyCoolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.enginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.enginePowerPerTon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.explosionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.fireExtinguishingRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getAllDataDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.gunYawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.hullArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Armor and Protection

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.invisibilityFactorAtShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.invisibilityMovingFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.invisibilityStillFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxSteeringLockAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.mechanicsReloadDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.minMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.minPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.piercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.pitchLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.radioDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeCamouflage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeMobility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeVisibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTimeSecs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTimeSecsSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.rocketAccelerationEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.rocketAccelerationReuseAndDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.rocketAccelerationSpeedLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shellLoadingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shellLoadingTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shotDispersionAngleSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.softGroundFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.speedLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.stunMaxDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.stunMinDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.switchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.switchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.switchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.temperatureAvgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.temperatureReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftBurstFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftInvisibilityMovingFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftInvisibilityStillFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSpeedModeSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSwitchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSwitchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSwitchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turretArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

**Additional Topics:** Armor and Protection

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turretRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turretYawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.twinGunSwitchFireModeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.twinGunTopSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.vehicleEnemySpottingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.vehicleGunShotDispersionTurretRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.vehicleWeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheelRiseSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSpeedModeSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSwitchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSwitchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSwitchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheelsRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "avgDamagePerMinute", 
    "clipFireRate", 
    "reloadTime"
  ], 
  "bases": [
    "gui.shared.items_parameters.params.VehicleParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams.avgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams.clipFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams.reloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.getParamExtendedData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams - **INHERITS** -> gui.shared.items_parameters.params.VehicleParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams.clipFireRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams.reloadTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._CmpVehicleParams.avgDamagePerMinute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **INHERITS** -> gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turretArmor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.minMutableDamage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasWheeledSwitchMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.hullArmor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.stunMaxDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSwitchOnTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoShootClipFireRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSpeedModeSpeed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSpeedModeSpeed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getRealSpeedLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.vehicleEnemySpottingTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.enginePowerPerTon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoReloadTimeSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__currentShot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shellLoadingTimeSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getPenalties (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.rocketAccelerationReuseAndDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasAutoReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getInvisibilityValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.artNotificationDelayFactorSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.twinGunTopSpeed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasClipGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftEnginePower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.minPiercingPower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheelRiseSpeed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoReloadTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.clipFireRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.speedLimits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.pitchLimits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcReloadTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shellLoadingTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.twinGunSwitchFireModeTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSwitchTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getTerrainResistanceFactors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getKpiValueFromSkillConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeArmor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSwitchOffTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.clipFireRateSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getAllDataDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.invisibilityMovingFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTimeSecsSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.mechanicsReloadDelay (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__mapGrounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shotDispersionAngle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcRealChassisRepairTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getChassisPhysics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasHydraulicSiegeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasDualGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasBurst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxMutableDamage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.switchOffTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasVehicleMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__speedLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chassisRotationSpeed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__adjustmentCoefficient (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turretRotationSpeed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.explosionRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasUnsupportedSwitchMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getEnginePhysics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.damagedModulesDetectionTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.switchOnTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.vehicleGunShotDispersionTurretRotation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.aimingTimeSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getSwitchOnTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheelsRotationSpeed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.invisibilityStillFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.artNotificationDelayFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.vehicleWeight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getEnginePower (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calculateCircularVisionRadius (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxHealth (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamagePerSecond (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.fireExtinguishingRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTimeSecs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._getVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turretYawLimits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasTurboshaftSwitchMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.getParamsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamagePerMinuteSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasUnlimitedClipGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.burstFireRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeMobility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSwitchOnTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getGunYawLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxPiercingPower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgPiercingPower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.circularVisionRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.switchTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.avgDamagePerMinute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.gunYawLimits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.aimingTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.radioDistance (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftInvisibilityMovingFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.rocketAccelerationSpeedLimits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcClipFireRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.shotDispersionAngleSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftBurstFireRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.temperatureReloadTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chassisRepairTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.damagedModulesDetectionTimeSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.circularVisionRadiusSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.damage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getSwitchOffTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chassisRepairTimeSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.reloadTimeSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.maxSteeringLockAngle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasTurret (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__hasTwinGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.wheeledSwitchTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calcClipFireRateSituational (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.piercingPower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeVisibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.chargeTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__shotDispersionAngle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.softGroundFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.autoShootClipFireRateSituational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativePower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getFactorValueFromSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams._VehicleParams__getPitchLimitsValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.relativeCamouflage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.temperatureAvgDamagePerMinute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.stunMinDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftSwitchOffTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.invisibilityFactorAtShot (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.rocketAccelerationEnginePower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.turboshaftInvisibilityStillFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleParams.enginePower (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator.processDiffParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._isHiddenBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._getHighlightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeSimpleParamHeaderVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeSimpleParamBottomVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._getExtraParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeExtraParamVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeLineSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator.getFormattedParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeAdvancedParamVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._makeExtraAdditionalBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehParamsBaseGenerator._isExtraParamEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.CrewTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehParamsValuesGenerator - **INHERITS** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehParamsValuesGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehParamsValuesGenerator._makeSimpleParamHeaderVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehParamsValuesGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehParamsValuesGenerator.setColorSchemes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehParamsValuesGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehParamsValuesGenerator._makeAdvancedParamVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.features (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.addFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.getDefaultState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.removePair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.toActionCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.removeUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.hasFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.setPair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.toRawData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.addUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.unlocks (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.getPair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.pairs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.removeFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState.clean (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData._VehCompareParametersData__showRevertButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.setIsInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.setVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.getParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.getFormattedParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.setCrewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.getVehicleIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.setConfigurationType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData.getDeltaParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData._getConfigurationType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._VehCompareParametersData._VehCompareParametersData__initParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehCompareView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehCompareView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehCompareView.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehCompareView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.IVehCompareView.updateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._BestParamsDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._BestParamsDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._BestParamsDict.addLen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._BestParamsDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters._BestParamsDict.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VEH_COMPARE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VEH_COMPARE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache._VehCompareBasketParamsCache__rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache._VehCompareBasketParamsCache__onNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache._VehCompareBasketParamsCache__addParamData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache.getParametersDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache._VehCompareBasketParamsCache__onVehCountChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehCompareBasketParamsCache._VehCompareBasketParamsCache__onVehParamsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.CONFIGURATION_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters - **IMPORTS** -> gui.shared.gui_items.vehicle_adjusters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **INHERITS** -> gui.shared.items_parameters.comparator.ItemsComparator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator._VehiclesComparator__getConditionalBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator._VehiclesComparator__getUnmatchedDependency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator.getExtendedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator.getPenalties (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator.hasBonusOfType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_parameters.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses (Runtime class dictionary)