# gui.shared.gui_items.processors.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.common
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:49

## Objects

### gui.shared.gui_items.processors.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "AsyncReturn", 
    "BadgesSelector", 
    "BattleResultsGetter", 
    "BigWorld", 
    "BuyBattleAbilitiesProcessor", 
    "CURRENCY_TO_SM_TYPE", 
    "ClaimRewardForPostProgression", 
    "ConvertBlueprintFragmentProcessor", 
    "Currency", 
    "CustomizationsBuyer", 
    "CustomizationsSeller", 
    "EMPTY_GEOMETRY_ID", 
    "FillingAllUntrainedPerksProcessor", 
    "FreeXPExchanger", 
    "GUI_ITEM_TYPE", 
    "GoldToCreditsExchanger", 
    "GroupedRequestProcessor", 
    "IEpicBattleMetaGameController", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "IWotPlusController", 
    "MESSENGER", 
    "MapsBlackListChanger", 
    "MapsBlackListRemover", 
    "MapsBlackListSetter", 
    "Money", 
    "NotificationPriorityLevel", 
    "OutfitApplier", 
    "PREMIUM_TYPE", 
    "PremiumAccountBuyer", 
    "PremiumBonusApplier", 
    "Processor", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "SM_TYPE", 
    "SystemMessages", 
    "TankmanBerthsBuyer", 
    "UseCrewBookProcessor", 
    "VehicleChangeNation", 
    "_MapsBlackListSelector", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "backport", 
    "copy", 
    "createSystemExchangeNotification", 
    "dependency", 
    "first", 
    "formatGoldPrice", 
    "formatPrice", 
    "getCurrentTime", 
    "getDiscountsRequiredForExchange", 
    "icons", 
    "logging", 
    "makeError", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "plugins", 
    "text_styles", 
    "time", 
    "validateOutfitComponent", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BadgesSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BadgesSelector._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BadgesSelector"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BadgesSelector._getMessagePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BadgesSelector"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BadgesSelector._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BadgesSelector"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.BattleResultsGetter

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
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BattleResultsGetter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BattleResultsGetter"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BattleResultsGetter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BattleResultsGetter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.BattleResultsGetter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BattleResultsGetter"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattleAbilitiesProcessor__epicMetaGameCtrl", 
    "_request", 
    "_requestChain"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._requestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression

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
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Progression and Economy, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.ClaimRewardForPostProgression"
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.ClaimRewardForPostProgression"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.ClaimRewardForPostProgression"
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.CustomizationsBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.CustomizationsBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.processors.common.CustomizationsBuyer._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.CustomizationsBuyer._getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.CustomizationsBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.processors.common.CustomizationsBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsBuyer"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.processors.common.CustomizationsSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.CustomizationsSeller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.processors.common.CustomizationsSeller._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.CustomizationsSeller._getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.CustomizationsSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.processors.common.CustomizationsSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.CustomizationsSeller"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.processors.common.EMPTY_GEOMETRY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor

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
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_GoldToCreditsExchanger__exchangeRatesProvider", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GoldToCreditsExchanger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GoldToCreditsExchanger"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.GoldToCreditsExchanger._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GoldToCreditsExchanger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.GroupedRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_lockedVehicleHandler", 
    "_makeErrorData", 
    "_makeSuccessData", 
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeErrorData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeSuccessData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.GroupedRequestProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController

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

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.MESSENGER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1328, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_MANAGEGROUPVIEW_TOOLTIPS_INPUT", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHCREDENTIALS_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHDISABLED_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_HEADER", 
    "CONTACTS_TOOLTIPS_SEARCHINPUT_CREDENTIALS", 
    "CUSTOM_CLIENT_ACTION_ADMIN_CHAT_COMMAND", 
    "DIALOGS_BSCHANNEL_CONTEXT_KICKPLAYER", 
    "DIALOGS_CHANNELS_BUTTONS_CLOSE", 
    "DIALOGS_CHANNELS_BUTTONS_CREATE", 
    "DIALOGS_CHANNELS_BUTTONS_SEARCHANDJOIN", 
    "DIALOGS_CHANNELS_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CONNECT", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_MESSAGE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_INFO", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_WARRNING", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_TITLE", 
    "DIALOGS_CONTACTS_BUTTONS_CLOSE", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOCLAN", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_COPYTOCLIPBORAD", 
    "DIALOGS_CONTACTS_CONTACT_CREATEPRIVATECHANNEL", 
    "DIALOGS_CONTACTS_CONTACT_MONEYTRANSFER", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_USERINFO", 
    "DIALOGS_CONTACTS_GROUP_SORTBYNAME", 
    "DIALOGS_CONTACTS_GROUP_SORTBYSTATUS", 
    "DIALOGS_CONTACTS_TITLE", 
    "DIALOGS_CONTACTS_TREE_CLAN", 
    "DIALOGS_CONTACTS_TREE_FRIENDS", 
    "DIALOGS_CONTACTS_TREE_FRIENDSHIP_REQUEST", 
    "DIALOGS_CONTACTS_TREE_IGNORED", 
    "DIALOGS_CONTACTS_TREE_MUTED", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CREATE", 
    "DIALOGS_CREATECHANNEL_LABELS_AUTONAME", 
    "DIALOGS_CREATECHANNEL_LABELS_FILLPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_NAME", 
    "DIALOGS_CREATECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_RETYPEPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_USEPASSWORD", 
    "DIALOGS_CREATECHANNEL_TITLE", 
    "DIALOGS_EVENTSQUAD_VEHICLE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFY", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYMULTITEAM", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYRANGE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MAX", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MIN", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_STEELHUNTING", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_DOMINATION", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_STEELHUNTING", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_JOIN", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_LABELS_RESULT", 
    "DIALOGS_SEARCHCHANNEL_LABELS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_TITLE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOFRIENDS", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOIGNORED", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_USERINFO", 
    "DIALOGS_SEARCHCONTACT_LABELS_RESULT", 
    "DIALOGS_SEARCHCONTACT_LABELS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_TITLE", 
    "DIALOGS_SERVICECHANNEL_TITLE", 
    "DIALOGS_SIMPLESQUAD_EPICBATTLE_VEHICLERESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_BATTLEROYALEHINT", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EPICBATTLEFORMATIONRESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EVENTFORMATIONRESTRICTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Social Features and Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Social Features and Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Missions and Objectives, User Interface, Localization and Text, Platform and System Integration

### gui.shared.gui_items.processors.common.MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.MESSENGER"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.MapsBlackListChanger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.MapsBlackListRemover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.MapsBlackListSetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.OutfitApplier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.OutfitApplier._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.OutfitApplier"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.OutfitApplier._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.OutfitApplier"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.PremiumBonusApplier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.common.PremiumBonusApplier._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumBonusApplier"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.common.PremiumBonusApplier._getMessagePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumBonusApplier"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.common.PremiumBonusApplier._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.PremiumBonusApplier"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor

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

### gui.shared.gui_items.processors.common.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.common.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.R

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

### gui.shared.gui_items.processors.common.RES_ICONS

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.common.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.common.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.common.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.common.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.common.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.common.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer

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
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.TankmanBerthsBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.TankmanBerthsBuyer"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.TankmanBerthsBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.TankmanBerthsBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.VehicleChangeNation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_comparisonBasket", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.VehicleChangeNation._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.VehicleChangeNation"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common.VehicleChangeNation._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.VehicleChangeNation"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.common.VehicleChangeNation._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.common.VehicleChangeNation"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.common._logger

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

### gui.shared.gui_items.processors.common.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.createSystemExchangeNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, goldAmount, defaultRate, baseRate, isPersonalUnlimRate, exchangeType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, User Interface, Social Features and Communication

### gui.shared.gui_items.processors.common.formatGoldPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.formatPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.getCurrentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.getDiscountsRequiredForExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, goldExchangeAmount, currentTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.makeI18nSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.validateOutfitComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.common.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.common.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.ClaimRewardForPostProgression - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.ClaimRewardForPostProgression._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._requestChain (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BuyBattleAbilitiesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MapsBlackListSetter - **INHERITS** -> gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.shared.gui_items.processors.common.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.CustomizationsSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsSeller._getTotalPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsSeller._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsSeller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsSeller - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsSeller._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BadgesSelector - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.BadgesSelector - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BadgesSelector._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BadgesSelector - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BadgesSelector._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BadgesSelector - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BadgesSelector._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.client_action (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.client_error_limit (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.client_error_shared (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.chat_action (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.personalMissionText (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.chat_error (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.client_error_contact (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.client_error_channel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.command_success (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MESSENGER - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.MESSENGER.listview_emptylist (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GoldToCreditsExchanger._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GoldToCreditsExchanger._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GoldToCreditsExchanger - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GoldToCreditsExchanger._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.CustomizationsBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.CustomizationsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsBuyer._getTotalPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.CustomizationsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.CustomizationsBuyer._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.ConvertBlueprintFragmentProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GroupedRequestProcessor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GroupedRequestProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GroupedRequestProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.GroupedRequestProcessor._makeErrorData (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.common - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.shared.gui_items.processors.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.PremiumBonusApplier - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.PremiumBonusApplier - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PremiumBonusApplier._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumBonusApplier - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PremiumBonusApplier._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumBonusApplier - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PremiumBonusApplier._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.MapsBlackListRemover - **INHERITS** -> gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.shared.gui_items.processors.common.VehicleChangeNation - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.VehicleChangeNation - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.VehicleChangeNation._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.VehicleChangeNation - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.VehicleChangeNation._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.VehicleChangeNation - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.VehicleChangeNation._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.shared.gui_items.processors.common - **IMPORTS** -> time (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.MapsBlackListChanger - **INHERITS** -> gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.TankmanBerthsBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.TankmanBerthsBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.TankmanBerthsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.TankmanBerthsBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BattleResultsGetter - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.BattleResultsGetter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BattleResultsGetter._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BattleResultsGetter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BattleResultsGetter._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.BattleResultsGetter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.BattleResultsGetter._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.OutfitApplier - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.OutfitApplier - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.OutfitApplier._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.OutfitApplier - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.OutfitApplier._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.FillingAllUntrainedPerksProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.common.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common._MapsBlackListSelector - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common._MapsBlackListSelector._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common._MapsBlackListSelector._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common._MapsBlackListSelector._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.common._MapsBlackListSelector - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common._MapsBlackListSelector._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.common.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.common.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.UseCrewBookProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.UseCrewBookProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.common.UseCrewBookProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.UseCrewBookProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PremiumAccountBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PremiumAccountBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PremiumAccountBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.PremiumAccountBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.PremiumAccountBuyer._PremiumAccountBuyer__getConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.common.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.gui_items.processors.common.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.common.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.common.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.common.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.common.FreeXPExchanger - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.FreeXPExchanger._FreeXPExchanger__makeConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.FreeXPExchanger._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.FreeXPExchanger._request (Runtime class dictionary)
- gui.shared.gui_items.processors.common.FreeXPExchanger - **DECLARES_METHOD** -> gui.shared.gui_items.processors.common.FreeXPExchanger._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.common - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)