# gui.shared.gui_items.processors.module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.module
- **Objects:** 291
- **Updated:** 2026-12-02 11:16:51

## Objects

### gui.shared.gui_items.processors.module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "AccountCommands", 
    "BattleAbilityInstaller", 
    "BigWorld", 
    "BookBuyer", 
    "BuyAndInstallItemProcessor", 
    "CURRENCY_TO_SM_TYPE", 
    "CommonModuleInstallProcessor", 
    "Currency", 
    "EVENT_BUS_SCOPE", 
    "EquipSideEffect", 
    "EquipmentInstaller", 
    "EquippedModernizedDeviceDestroyProcessor", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IGuiItemsFactory", 
    "ILobbyContext", 
    "ITEM_PRICE_EMPTY", 
    "ItemDestroyProcessorMessage", 
    "ItemProcessor", 
    "ItemRemovalByDemountKitEvent", 
    "MULTIPLE_SELLING_TEMPLATE", 
    "ModuleBuyer", 
    "ModuleDeconstruct", 
    "ModuleInstallProcessor", 
    "ModuleProcessor", 
    "ModuleSeller", 
    "ModuleTradeProcessor", 
    "ModuleUpgradeProcessor", 
    "MultipleModulesSeller", 
    "OptDeviceInstaller", 
    "OptDeviceRemoveProcessorMessage", 
    "OptDevicesDemountProcessorMessage", 
    "OtherModuleInstaller", 
    "PreviewVehicleModuleInstaller", 
    "PreviewVehicleTurretInstaller", 
    "Processor", 
    "R", 
    "SM_TYPE", 
    "TurretInstaller", 
    "VehicleGun", 
    "VehicleItemProcessor", 
    "VehicleTurret", 
    "_formatCurrencyValue", 
    "_getIconHtmlTagForCurrency", 
    "_logger", 
    "_wrapHtmlMessage", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatPrice", 
    "g_eventBus", 
    "getBWFormatter", 
    "getInstallerProcessor", 
    "getItemBuyPrice", 
    "getPreviewInstallerProcessor", 
    "icons", 
    "logging", 
    "makeHtmlString", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "plugins", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BattleAbilityInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleAbilityInstaller__epicMetaGameCtrl", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BattleAbilityInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BattleAbilityInstaller"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.module.BattleAbilityInstaller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BattleAbilityInstaller"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BookBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMsgCtx"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleBuyer"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BookBuyer._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BookBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BuyAndInstallItemProcessor__getAdditionalMessages", 
    "_BuyAndInstallItemProcessor__makeConflictMsg", 
    "_formApplyMessage", 
    "_getItemConfirmationData", 
    "_installConfirmatorPluginCls", 
    "_request", 
    "_response", 
    "_storeConfirmatorPluginCls", 
    "_successHandler", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleBuyer"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__getAdditionalMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__makeConflictMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conflictedText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._formApplyMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._getItemConfirmationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conflictMsg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._installConfirmatorPluginCls

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._storeConfirmatorPluginCls

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.CommonModuleInstallProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor", 
    "gui.shared.gui_items.processors.VehicleItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.EquipSideEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_AUTO_LOADED", 
    "AMMO_AUTO_LOAD_FAILED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Visual Effects, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.EquipSideEffect._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.EquipSideEffect"
}

**Additional Topics:** Visual Effects, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.EquipmentInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.EquipmentInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.EquipmentInstaller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.EquipmentInstaller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.EquipmentInstaller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Damage and Destruction, User Interface

### gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Events and Handlers, User Interface

### gui.shared.gui_items.processors.module.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.gui_items.processors.module.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.gui_items.processors.module.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage"
}

**Additional Topics:** Damage and Destruction, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.ItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ItemProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ItemProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ItemRemovalByDemountKitEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CANCELED", 
    "DECLARED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.MULTIPLE_SELLING_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

multipleSelling/{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getItemCurrencyAndPrice", 
    "_getOpPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleBuyer._getItemCurrencyAndPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module.ModuleBuyer._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleBuyer._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleDeconstruct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleSeller"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleDeconstruct._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleDeconstruct"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleInstallProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor", 
    "gui.shared.gui_items.processors.VehicleItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleInstallProcessor._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleInstallProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_PREFIX", 
    "ITEMS_MSG_PREFIXES", 
    "_errorHandler", 
    "_formMessage", 
    "_getMsgCtx"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleProcessor._formMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleProcessor._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleSeller._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleSeller"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleSeller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleSeller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleTradeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOpPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleTradeProcessor._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleTradeProcessor._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleUpgradeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleUpgradeProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.ModuleUpgradeProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.MultipleModulesSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.MultipleModulesSeller._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.MultipleModulesSeller._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.MultipleModulesSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.MultipleModulesSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.MultipleModulesSeller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceInstaller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceInstaller._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceInstaller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceInstaller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OptDeviceRemoveProcessorMessage__itemsCache", 
    "_OptDeviceRemoveProcessorMessage__wotPlusController", 
    "_getMsgCtx", 
    "_getSuccessMsgType", 
    "makeSuccessMsg"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getSuccessMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage.makeSuccessMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getLayoutPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.OtherModuleInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.OtherModuleInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.OtherModuleInstaller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "OTHER_PREVIEW_MODULES", 
    "_request", 
    "itemsFactory"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.OtherModuleInstaller"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_findAvailableGun", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.TurretInstaller"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._findAvailableGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.module.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.module.TurretInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_findAvailableGun", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns

### gui.shared.gui_items.processors.module.TurretInstaller._findAvailableGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.TurretInstaller"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns

### gui.shared.gui_items.processors.module.TurretInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.TurretInstaller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.module.TurretInstaller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.TurretInstaller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Turrets and Guns

### gui.shared.gui_items.processors.module.VehicleGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun._getDefaultAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun._getMaxAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.defaultAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.getReloadingType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadableWithBoost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isAutoShoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isClipGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isDamageMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isLowChargeShotGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.isNonPiercingDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** Damage and Destruction, User Interface, Penetration and Ricochets, Platform and System Integration

### gui.shared.gui_items.processors.module.VehicleGun.isTwinGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.maxAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleGun.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleGun"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.module.VehicleTurret

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isGunCarriage", 
    "isInstalled", 
    "mayInstall"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.VehicleTurret.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.VehicleTurret.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.VehicleTurret.isGunCarriage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.VehicleTurret.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module.VehicleTurret.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.module.VehicleTurret"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns, Vehicles

### gui.shared.gui_items.processors.module._formatCurrencyValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module._getIconHtmlTagForCurrency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.module._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.shared.gui_items.processors.module._wrapHtmlMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.formatPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.getBWFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.getInstallerProcessor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.getItemBuyPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, currency, shop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.getPreviewInstallerProcessor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.makeI18nSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.module.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.module.OptDeviceInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDeviceInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDeviceInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDeviceInstaller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDeviceInstaller._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.TurretInstaller (Runtime class __bases__)
- gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._findAvailableGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.PreviewVehicleTurretInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.TurretInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.TurretInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.TurretInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.TurretInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.TurretInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.TurretInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.TurretInstaller._findAvailableGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BookBuyer - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleBuyer (Runtime class __bases__)
- gui.shared.gui_items.processors.module.BookBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BookBuyer._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.ItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.module.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.OtherModuleInstaller (Runtime class __bases__)
- gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.PreviewVehicleModuleInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleSeller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleSeller._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquipSideEffect - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EquipSideEffect - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.EquipSideEffect._member_type_ (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ItemRemovalByDemountKitEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OtherModuleInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OtherModuleInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OtherModuleInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.ModuleTradeProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleTradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleTradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleBuyer (Runtime class __bases__)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__makeConflictMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__getAdditionalMessages (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._formApplyMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._storeConfirmatorPluginCls (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._getItemConfirmationData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._installConfirmatorPluginCls (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BuyAndInstallItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleBuyer._getSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleBuyer._getItemCurrencyAndPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleBuyer._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleTurret - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.processors.module.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleTurret.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleTurret - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.VehicleTurret.isGunCarriage (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleTurret - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.VehicleTurret.iconName (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleTurret.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleTurret.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.VehicleGun - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.VehicleGun.userType (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isClipGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.VehicleGun.iconName (Runtime property descriptor)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isDualGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.ModuleDeconstruct - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleSeller (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleDeconstruct - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleDeconstruct._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.EquippedModernizedDeviceDestroyProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BattleAbilityInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.BattleAbilityInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BattleAbilityInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.BattleAbilityInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.BattleAbilityInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.module - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.processors.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.module.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.processors.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor - **INHERITS** -> gui.shared.gui_items.processors.VehicleItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleInstallProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleInstallProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleInstallProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDeviceRemoveProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.VehicleItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleProcessor - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleProcessor._formMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ModuleUpgradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ModuleUpgradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EquipmentInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.EquipmentInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.EquipmentInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EquipmentInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.EquipmentInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.MultipleModulesSeller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.MultipleModulesSeller._getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.module.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.MultipleModulesSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.MultipleModulesSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.module.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.MultipleModulesSeller._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.ItemDestroyProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.OptDevicesDemountProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor - **INHERITS** -> gui.shared.gui_items.processors.VehicleItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.module.CommonModuleInstallProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.module.CommonModuleInstallProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.module.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)