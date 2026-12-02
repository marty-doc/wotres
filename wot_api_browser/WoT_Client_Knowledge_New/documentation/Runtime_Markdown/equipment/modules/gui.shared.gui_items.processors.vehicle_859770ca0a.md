# gui.shared.gui_items.processors.vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.vehicle
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:55

## Objects

### gui.shared.gui_items.processors.vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 118, 
  "attribute_names": [
    "AccountCommands", 
    "AutoFillVehicleLayoutProcessor", 
    "BattleAbilitiesApplyProcessorMessage", 
    "BattleBoostersApplyProcessorMessage", 
    "BigWorld", 
    "BuyAndInstallBattleBoostersProcessor", 
    "BuyAndInstallConsumablesProcessor", 
    "BuyAndInstallShellsProcessor", 
    "CLIENT_COMMAND_SOURCES", 
    "CURRENCY_TO_SM_TYPE", 
    "ConsumablesApplyProcessorMessage", 
    "Currency", 
    "DismountEnhancementProcessor", 
    "EMPTY_ITEM", 
    "EQUIPMENT_TYPES", 
    "EasyTankEquipApplyProcessor", 
    "EasyTankEquipApplyProcessorMessage", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRestoreController", 
    "ITradeInController", 
    "InstallBattleAbilitiesProcessor", 
    "ItemBuyProcessorMessage", 
    "ItemPrice", 
    "ItemProcessor", 
    "LayoutApplyProcessorMessage", 
    "MONEY_UNDEFINED", 
    "Money", 
    "OptDeviceRemoveProcessorMessage", 
    "OptDevicesApplyProcessorMessage", 
    "OptDevicesInstaller", 
    "Processor", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RentType", 
    "SEASON_NAME_BY_TYPE", 
    "SM_TYPE", 
    "SYSTEM_MESSAGES", 
    "SeasonType", 
    "SetEnhancementProcessor", 
    "ShellsApplyProcessorMessage", 
    "SoftException", 
    "SystemMessages", 
    "VEHICLE_SETTINGS_FLAG", 
    "VehicleAutoBattleBoosterEquipProcessor", 
    "VehicleAutoEquipProcessor", 
    "VehicleAutoLoadProcessor", 
    "VehicleAutoRepairProcessor", 
    "VehicleAutoReturnProcessor", 
    "VehicleAutoStyleEquipProcessor", 
    "VehicleBuyer", 
    "VehicleFavoriteProcessor", 
    "VehicleReceiveProcessor", 
    "VehicleRenter", 
    "VehicleRepairer", 
    "VehicleRestoreInfo", 
    "VehicleRestoreProcessor", 
    "VehicleSeller", 
    "VehicleSettingsProcessor", 
    "VehicleSlotBuyer", 
    "VehicleTmenXPAccelerator", 
    "VehicleTradeInProcessor", 
    "VehicleTradeInProcessorBase", 
    "ZERO_MONEY", 
    "_SEASON_RENT_DURATION_KEY", 
    "_getUniqueVehicleSellConfirmator", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "calculateSpendMoney", 
    "chain", 
    "dependency", 
    "formatPrice", 
    "formatTime", 
    "g_tankActiveCamouflage", 
    "getBWFormatter", 
    "getCustomizationItemSellCountForVehicle", 
    "getDismantlingForMoneyToInventoryDevices", 
    "getDismantlingToInventoryDevices", 
    "getMainVehicleInNationGroup", 
    "getNationGroupID", 
    "getStyle", 
    "getSumPrice", 
    "getTimeLeftInfo", 
    "getVehicleBattleBoostersLayoutPrice", 
    "getVehicleConsumablesLayoutPrice", 
    "getVehicleOptionalDevicesLayoutPrice", 
    "getVehicleShellsLayoutPrice", 
    "hasNationGroup", 
    "icons", 
    "logging", 
    "makeAllPairsDiscardMsg", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeString", 
    "makeSuccess", 
    "makeVehiclePostProgressionUnlockMsg", 
    "parseRentID", 
    "proc_plugs", 
    "reduce", 
    "showVehicleReceivedResultMessages", 
    "text_styles", 
    "time_utils", 
    "tryToLoadDefaultShellsLayout", 
    "validateOutfitComponent", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BuyAndInstallBattleBoostersProcessor__getLayoutRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._BuyAndInstallBattleBoostersProcessor__getLayoutRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BuyAndInstallConsumablesProcessor__getLayoutRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage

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
    "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage._getLayoutPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.DismountEnhancementProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.DismountEnhancementProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.DismountEnhancementProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage._getLayoutPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage"
}

**Additional Topics:** Vehicles, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController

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

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_InstallBattleAbilitiesProcessor__epicMetaGameCtrl", 
    "_InstallBattleAbilitiesProcessor__getCurrentSkills", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._InstallBattleAbilitiesProcessor__getCurrentSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.ItemProcessor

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ItemProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ItemProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage._getLayoutPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.OptDevicesInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.OptDevicesInstaller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.OptDevicesInstaller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.OptDevicesInstaller"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.OptDevicesInstaller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.R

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

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.RentType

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, Battle Logic, Client-Server Communication, User Interface

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Social Features and Communication, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Social Features and Communication, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Logging and Diagnostics, Vehicles

### gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Vehicles

### gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage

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
    "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage._getLayoutPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage"
}

**Additional Topics:** Ballistics and Shells, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage"
}

**Additional Topics:** Ballistics and Shells, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.VEHICLE_SETTINGS_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AUTO_EQUIP", 
    "AUTO_EQUIP_BOOSTER", 
    "AUTO_LOAD", 
    "AUTO_RENT_CUSTOMIZATION", 
    "AUTO_REPAIR", 
    "AUTO_RETURN", 
    "GROUP_0", 
    "NONE", 
    "NO_BATTLE", 
    "ORIGINAL_CREW", 
    "XP_TO_TMAN"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleAutoLoadProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleBuyer._getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleBuyer._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleBuyer._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleBuyer._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.VehicleBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleFavoriteProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleRenter__getRentPrice", 
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter._VehicleRenter__getRentPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentID, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter._getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRenter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.VehicleRenter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRenter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRepairer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRepairer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRepairer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleRepairer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRepairer"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.VehicleRepairer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleRepairer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleSeller__accumulatePrice", 
    "_VehicleSeller__formatPrice", 
    "_VehicleSeller__getGainSpendMoney", 
    "_VehicleSeller__hasPairModification", 
    "_VehicleSeller__lobbyContext", 
    "_VehicleSeller__restore", 
    "_VehicleSeller__splitDataByVehicle", 
    "_VehicleSeller__splitInventory", 
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "boosters", 
    "customizationItems", 
    "eqs", 
    "gainMoney", 
    "getCurrencyString", 
    "inventory", 
    "isCrewDismiss", 
    "isDismantlingForMoney", 
    "isRemovedAfterRent", 
    "itemsForDemountKit", 
    "itemsFreeToDemount", 
    "nationGroupVehs", 
    "optDevs", 
    "shells", 
    "spendMoney", 
    "usedDemountKitsCount", 
    "vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__accumulatePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__formatPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__getGainSpendMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentVehicle, vehicles, vehShells, vehEqs, boosters, optDevicesToSell, inventory, customizationItems, itemsForDemountKit, itemsForFreeDemount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__splitDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__splitInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.vehicle.VehicleSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleSeller.getCurrencyString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleSeller"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleTradeInProcessor__tradeIn", 
    "_getBuyingFunc", 
    "_getPluginsList", 
    "_getPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor._getBuyingFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle._getUniqueVehicleSellConfirmator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.chain"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.vehicle.chain"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.formatTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.g_tankActiveCamouflage

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, User Interface

### gui.shared.gui_items.processors.vehicle.getDismantlingForMoneyToInventoryDevices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevicesToSell, itemsForDemountKit, *vehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.getNationGroupID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.getSumPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, vehicle, crewType, buyShells, consumables)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.getVehicleBattleBoostersLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.gui_items.processors.vehicle.getVehicleConsumablesLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.getVehicleShellsLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.makeAllPairsDiscardMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.makeVehiclePostProgressionUnlockMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.vehicle.showVehicleReceivedResultMessages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.vehicle.validateOutfitComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.vehicle.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

## Relationships

- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer._getSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer._getPluginsList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer._getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer._getApplyingConsumables (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.chain - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.chain.from_iterable (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.chain - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.chain.next (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.DismountEnhancementProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.DismountEnhancementProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.DismountEnhancementProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._getSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._getPluginsList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._VehicleRenter__getRentPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRenter._getApplyingConsumables (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.ItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.ItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ConsumablesApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRepairer - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleRepairer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRepairer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRepairer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRepairer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRepairer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRepairer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDevicesApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.VehicleFavoriteProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleAutoLoadProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.OptDevicesInstaller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDevicesInstaller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ShellsApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallBattleBoostersProcessor._BuyAndInstallBattleBoostersProcessor__getLayoutRaw (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__getGainSpendMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__splitDataByVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__splitInventory (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__accumulatePrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller._VehicleSeller__formatPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSeller.getCurrencyString (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor._getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor._getPluginsList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessor._getBuyingFunc (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._InstallBattleAbilitiesProcessor__getCurrentSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.InstallBattleAbilitiesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTmenXPAccelerator._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage._ItemBuyProcessorMessage__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemBuyProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleAutoBattleBoosterEquipProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getConsumablesRaw (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getShellsRaw (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase._getSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase._getPluginsList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase._getBuyingFunc (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage._LayoutApplyProcessorMessage__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.LayoutApplyProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getConfig (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleAutoStyleEquipProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleSlotBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.SeasonType - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor._getSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor._getPluginsList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor._getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor._getActualVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.OptDeviceRemoveProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.OptDeviceRemoveProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDeviceRemoveProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.OptDeviceRemoveProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDeviceRemoveProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.OptDeviceRemoveProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.OptDeviceRemoveProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor._getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor._getPluginsList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor._getSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BattleBoostersApplyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.BattleBoostersApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BattleBoostersApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BattleBoostersApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BattleBoostersApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BattleAbilitiesApplyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.BattleAbilitiesApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BattleAbilitiesApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BattleAbilitiesApplyProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BattleAbilitiesApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleAutoEquipProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.SetEnhancementProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.SetEnhancementProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.SetEnhancementProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleAutoReturnProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleAutoReturnProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleAutoReturnProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleAutoReturnProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleAutoReturnProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleAutoRepairProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **INHERITS** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo.isUnlimited (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo.getRestoreTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo.getRestoreCooldownTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo.isLimited (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo.isInCooldown (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.VehicleRestoreInfo._VehicleRestoreInfo__getTimeGone (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.vehicle.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesForDemountKit (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getEasyTankEquipData (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesFreeDemount (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingOptDevices (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingConsumables (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForOptDevices (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForEqs (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingStyle (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForShells (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForDemountedOptDevices (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingShells (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForStyle (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallShellsProcessor._BuyAndInstallShellsProcessor__getShellsRaw (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.vehicle.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.processors.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.vehicle.ItemPrice.isActionPrice (Runtime class dictionary)