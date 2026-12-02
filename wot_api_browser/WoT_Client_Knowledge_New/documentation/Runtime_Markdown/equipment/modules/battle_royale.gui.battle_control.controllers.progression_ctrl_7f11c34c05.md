# battle_royale.gui.battle_control.controllers.progression_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.progression_ctrl
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:35

## Objects

### battle_royale.gui.battle_control.controllers.progression_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BATTLE_VIEW_ALIASES", 
    "BRInitialModules", 
    "BigWorld", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IBattleSessionProvider", 
    "IGuiItemsFactory", 
    "INotificationManagerListener", 
    "IProgressionController", 
    "IProgressionListener", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ModulesInstaller", 
    "ProgressionController", 
    "SoftException", 
    "TmpBRProgressionCacheRecord", 
    "UpgradeProhibitionReason", 
    "Vehicle", 
    "ViewComponentsController", 
    "_BattleRoyaleArenaLevel", 
    "_MAX_PERCENT_AMOUNT", 
    "_ModuleChangeRequester", 
    "_ProgressionWindowCtrl", 
    "_SelectedModulesStorage", 
    "_UpgradesAvailability", 
    "_VehicleHolder", 
    "_VehicleModulesStorage", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "avatar_getter", 
    "createGuiVehicle", 
    "dependency", 
    "getPreviewInstallerProcessor", 
    "getTypeOfCompactDescr", 
    "logging", 
    "sf_battle", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "addRuntimeView", 
    "getCurrentVehicle", 
    "getCurrentVehicleLevel", 
    "getInstalledOnVehicleAnalogByIntCD", 
    "getModule", 
    "getWindowCtrl", 
    "isModuleSelected", 
    "isVehicleReady", 
    "maxLevel", 
    "mayInstallModule", 
    "mayInstallModuleOnVehicle", 
    "onVehicleUpgradeFinished", 
    "onVehicleUpgradeStarted", 
    "removeRuntimeView", 
    "setAverageBattleLevel", 
    "updateVehicleReadinessTime", 
    "updateVehicleXP", 
    "updateXP", 
    "vehicleUpgradeRequest", 
    "vehicleUpgradeResponse", 
    "vehicleVisualChangingFinished", 
    "vehicleVisualChangingStarted"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.addRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getInstalledOnVehicleAnalogByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getWindowCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isModuleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isVehicleReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.maxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModuleOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleItem, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.removeRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.setAverageBattleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleReadinessTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldownTime, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, observedVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, moduleItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, successfullyProcessed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addModule", 
    "getModules", 
    "getRecordID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.addModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getRecordID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.UpgradeProhibitionReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMBATING", 
    "DROWNING", 
    "NOT_DROWN", 
    "OVERTURNED", 
    "SETTLING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, File System and Packages, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, File System and Packages, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, File System and Packages, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, File System and Packages, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Animation, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, File System and Packages, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** User Interface, Entities and Components

### battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface, Entities and Components

### battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface, Entities and Components

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ProgressionWindowCtrl__disposeProgressionWindow", 
    "_ProgressionWindowCtrl__onProgressionWindowDisposed", 
    "_ProgressionWindowCtrl__onViewAddedToContainer", 
    "_ProgressionWindowCtrl__progressionWindow", 
    "app", 
    "closeWindow", 
    "dispose", 
    "isWindowOpened", 
    "onTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__disposeProgressionWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_UpgradesAvailability__STRATEGIC_MODES", 
    "_UpgradesAvailability__available", 
    "_UpgradesAvailability__cbCooldownID", 
    "_UpgradesAvailability__checkAvailability", 
    "_UpgradesAvailability__disableUpgrades", 
    "_UpgradesAvailability__enableUpgrades", 
    "_UpgradesAvailability__isStrategicMode", 
    "_UpgradesAvailability__stopPreviousTimer", 
    "_UpgradesAvailability__viewComponents", 
    "canUpgrade", 
    "destroy", 
    "onCameraChanged", 
    "onVehicleStatusChanged", 
    "setCooldown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__checkAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__disableUpgrades

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__enableUpgrades

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__stopPreviousTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.canUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onVehicleStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.setCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldownTime, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_VehicleHolder__currentVehicleLevel", 
    "_VehicleHolder__getCurrentLvl", 
    "_VehicleHolder__initFromCD", 
    "_VehicleHolder__initialVehicle", 
    "_VehicleHolder__initialize", 
    "_VehicleHolder__itemsFactory", 
    "_VehicleHolder__modulesHolder", 
    "_VehicleHolder__onVehicleEnterWorld", 
    "_VehicleHolder__processInstallModule", 
    "_VehicleHolder__sessionProvider", 
    "_VehicleHolder__vehicle", 
    "_VehicleHolder__vehicleChangeCallback", 
    "destroy", 
    "getInitialVehicle", 
    "getVehicle", 
    "getVehicleLevel", 
    "installModule", 
    "recreateVehicle", 
    "setInitialModule", 
    "setInitialTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__getCurrentLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initFromCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__processInstallModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getInitialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.installModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretCD, gunCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleModulesStorage__itemsFactory", 
    "_VehicleModulesStorage__registerItem", 
    "destroy", 
    "getInstalledOnVehicleAnalogByIntCD", 
    "getModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage._VehicleModulesStorage__registerItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCD, moduleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getInstalledOnVehicleAnalogByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### battle_royale.gui.battle_control.controllers.progression_ctrl._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### battle_royale.gui.battle_control.controllers.progression_ctrl.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### battle_royale.gui.battle_control.controllers.progression_ctrl.getPreviewInstallerProcessor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

## Relationships

- battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initFromCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getInitialVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.recreateVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.installModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initialize (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__getCurrentLvl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__processInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage._VehicleModulesStorage__registerItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__checkAvailability (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__enableUpgrades (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__disableUpgrades (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.setCooldown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.canUpgrade (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onVehicleStatusChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__stopPreviousTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onCameraChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.UpgradeProhibitionReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeDescr (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoReturn (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasTurrets (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcSellPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleLabel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.radio (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentPromotion (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lastCrew (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getShortInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isGroupReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getExtraIconInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActions (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.consumables (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsActive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableShortUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.settings (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.gun (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.initCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestoreAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchors (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__createModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clanLock (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.optDevices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgression (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgressionItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionExists (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWheeledTech (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tags (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._buildCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSelected (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionActive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getNewC11nItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasNationGroup (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.miscAttrs (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setOutfits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEvent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfitComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPurchased (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRepair (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.chassis (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoadFull (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeBigIconResource (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.bonuses (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._compare (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.buyPrices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isStorageHidden (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canSell (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWotPlus (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.checkUndamagedState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.turret (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInBattle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getGUIEmblemID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lock (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCollectible (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.type (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.engine (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupIdx (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInUnit (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconContour (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPerfectCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleBoosters (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.repairCost (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canNotBeSold (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setupLayouts (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getMechanics (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSeasonRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.discountPercentage (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEarnCrystals (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasConsumables (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAwaitingBattle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parserOptDevs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActionsLabels (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToFight (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isScout (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotExists (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.restorePrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getSimilarCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeXpReserve (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBonusCamo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeOfLockingArena (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupNum (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isXPToTman (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquipFull (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoEmpty (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasStyle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBattleTurrets (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.currentSeasonRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearCustomState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftTime (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayPurchase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFavorite (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconSmall (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLockMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isObserver (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRecentlyRestored (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRentPackages (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.unlockedBy (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeIn (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExternalRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isBroken (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.maxRentDuration (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crew (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRented (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquip (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSecret (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMinSize (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewHidden (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestorePossible (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUniqueLight (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgressionAvailability (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.dailyXPFactor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentCompensation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremiumIGR (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.name (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomDealOver (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.level (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeOff (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOptionalDevices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPreviewAllowed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRentStyle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremium (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLimitedRestore (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeExchange (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.groupIDs (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecom (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryTime (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnique (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeInAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasModulesToSelect (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.health (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.invID (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsOver (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMaxSize (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftWins (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasShells (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getDescriptor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.createAppliedOutfits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFullyElite (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modules (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.outfits (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledForBuy (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUnique (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentDuration (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFull (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getShopIcon (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoad (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.xp (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasDisclaimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInPrebattle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomStateSet (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearPostProgression (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shells (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestore (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFull (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._mayPurchase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAlive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parseCompDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.compactDescr (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleAbilities (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isElite (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSpecial (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnrecoverable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOutfitLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fuelTank (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fullDescription (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentPackages (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.copyCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerTag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crewIndices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._sortByType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasCrew (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEquipmentLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCustomState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.calcCrewBonuses (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.activeInNationGroup (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modelState (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.role (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isModeHidden (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentPrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotActive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.icon (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.userName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgression (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryState (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBonusCamo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationApplied (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isModuleSelected (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isVehicleReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModuleOnVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getWindowCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.maxLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord - **INHERITS** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.unpack (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.pack (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.addModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getRecordID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__disposeProgressionWindow (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__onViewAddedToContainer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.app (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.dispose (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.closeWindow (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__onProgressionWindowDisposed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.isWindowOpened (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.BATTLE_VIEW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.addIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.isSelected (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.dispose (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.removeIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage._SelectedModulesStorage__flush (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller.getItemsThisModuleUnlocks (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller.checkModuleValidity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.baseXP (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.resetXpChangedFlag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.percent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.targetXP (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.updateXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.observedVehicleIsChanged (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.xpIsChanged (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.diff (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.xp (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__getLevelByXp (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.level (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.diffAfterLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__getPercent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.isMaxLvlAchieved (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.levelIsChanged (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.maxLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__reInitData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules - **INHERITS** -> gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules.getRecordID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.sf_battle - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.vehicleChangeRequestSent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleChangeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setUpgradeEnabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.updateData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.selectVehicleModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setUpgradeDisabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.onMaxLvlAchieved (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener.addNotificationManager (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.request (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.processResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.vehicleUpgradeStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.vehicleUpgradeFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.mayInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester._ModuleChangeRequester__doRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createTankman (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createBadge (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createShell (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IProgressionController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__cacheInitialModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__notifyVehicleChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onRespawnBaseMoving (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleUpgradeRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.updateXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.selectVehicleModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.isVehicleReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__updateViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleUpgradeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.updateVehicleReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__unregisterSelectedModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__installInitialModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__registerSelectedModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onCameraChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.mayInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__cacheModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.mayInstallModuleOnVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getInitialVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.onVehicleStatusChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getCurrentVehicleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.isModuleSelected (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.maxLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__loadCachedProgress (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getWindowCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)