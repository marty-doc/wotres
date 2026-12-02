# gui.prb_control.entities.base.unit.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.actions_validator
- **Objects:** 334
- **Updated:** 2026-12-02 11:15:15

## Objects

### gui.prb_control.entities.base.unit.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BaseActionsValidator", 
    "CommanderValidator", 
    "ExceptDevModeValidator", 
    "UNIT_RESTRICTION", 
    "UnitActionsValidator", 
    "UnitLevelsValidator", 
    "UnitPlayerValidator", 
    "UnitSlotsValidator", 
    "UnitStateValidator", 
    "UnitVehiclesValidator", 
    "ValidationResult", 
    "Vehicle", 
    "findFirst", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.CommanderValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.unit.actions_validator.CommanderValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.base.unit.actions_validator.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator", 
    "getLevelsValidator", 
    "getPlayerValidator", 
    "getSlotsValidator", 
    "getStateValidator", 
    "getVehiclesValidator", 
    "validateStateToStartBattle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.validateStateToStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

**Additional Topics:** Battle Logic, User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_areVehiclesSelected", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._areVehiclesSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_getVehiclesInfo", 
    "_isCheckForRent", 
    "_isValidMode", 
    "_isVehicleSuitableForMode", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isCheckForRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isValidMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.unit.actions_validator.Vehicle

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

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_validator.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.actions_validator.g_currentVehicle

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

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._areVehiclesSelected (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.CommanderValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.CommanderValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.type (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.name (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.level (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.health (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.role (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isCheckForRent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isValidMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)